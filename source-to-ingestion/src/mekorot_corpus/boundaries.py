from __future__ import annotations

import json
import re
import subprocess
import tempfile
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from .util import write_json
from .cleaning import clean_text


CONTROL_RE = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069]")
SPACE_RE = re.compile(r"\s+")
TRAILING_LINE_NUMBER_RE = re.compile(r"\s+\d+\s*$")
NUMBERED_SUGYA_RE = re.compile(r"סוגי[אה]\s*(?:(\d+)([א-ת]?)\s*)?:\s*(\d+)?")
BRACKET_HEADING_RE = re.compile(r"^\[\s*\d+\s*\]")
SUGYA_HEADING_RE = re.compile(r"(?:סוגי[אה]\s*(?:\d+[א-ת]?\s*)?:\s*\d*[א-ת]?|^\[\s*\d+\s*\])")
HEBREW_RE = re.compile(r"[א-ת]")
MISHNAH_HEADING_RE = re.compile(r"^(?:\[משנה\b|פרק\s+.+משנה\b)")
WORD_RE = re.compile(r"[0-9A-Za-zא-ת]+")
DAF_RE = re.compile(r"([א-ת][א-ת\u05f3\u05f4\"']*)\s+ע[\u05f4\"]?([אב])")
HEBREW_VALUES = {
    **{char: value for char, value in zip("אבגדהוזחט", range(1, 10))},
    **{char: value for char, value in zip("יכלמנסעפצ", range(10, 100, 10))},
    **{char: value for char, value in zip("קרשת", range(100, 500, 100))},
}


def strip_controls(value: str) -> str:
    return CONTROL_RE.sub("", value)


def normalized_with_offsets(value: str) -> tuple[str, list[int]]:
    """Return search-normalized Hebrew text and an index back to the original string."""
    output: list[str] = []
    offsets: list[int] = []
    pending_space = False
    for index, char in enumerate(value):
        if unicodedata.category(char) in {"Mn", "Cf"}:
            continue
        if char.isalnum() or "א" <= char <= "ת":
            if pending_space and output:
                output.append(" ")
                offsets.append(index)
            output.append(char.lower())
            offsets.append(index)
            pending_space = False
        else:
            pending_space = True
    return "".join(output), offsets


def normalize_search(value: str) -> str:
    return normalized_with_offsets(value)[0]


def _hebrew_number(value: str) -> int:
    return sum(HEBREW_VALUES.get(char, 0) for char in value)


def _label_daf(label: str) -> str | None:
    match = None
    for parenthetical in reversed(re.findall(r"\(([^()]*)\)", label)):
        inside = DAF_RE.search(parenthetical)
        if inside:
            match = inside
            break
    if match is None:
        matches = list(DAF_RE.finditer(label))
        match = matches[-1] if matches else None
    if match is None:
        return None
    number = _hebrew_number(match.group(1))
    return f"{number}{'a' if match.group(2) == 'א' else 'b'}" if number else None


def _source_leaves(doc: dict[str, Any]) -> list[dict[str, Any]]:
    title = str(doc.get("title") or "")
    tree = doc.get("text")
    if not isinstance(tree, list):
        raise ValueError("base text must contain a text array")
    leaves: list[dict[str, Any]] = []
    for daf_index, daf_value in enumerate(tree):
        if not isinstance(daf_value, list):
            continue
        if daf_index < 2:
            daf = f"index-{daf_index + 1}"
        else:
            daf = f"{daf_index // 2 + 1}{'a' if daf_index % 2 == 0 else 'b'}"
        for line_index, raw in enumerate(daf_value):
            if not isinstance(raw, str) or not raw:
                continue
            cleaned, unknown = clean_text(raw)
            if unknown or not cleaned:
                continue
            leaves.append({"ref": f"{title} {daf}:{line_index + 1}", "daf": daf, "text": cleaned})
    return leaves


def _word_spans(text: str) -> tuple[list[str], list[tuple[int, int]]]:
    normalized, offsets = normalized_with_offsets(text)
    words: list[str] = []
    spans: list[tuple[int, int]] = []
    for match in WORD_RE.finditer(normalized):
        words.append(match.group())
        start = offsets[match.start()]
        end = offsets[match.end() - 1] + 1
        spans.append((start, end))
    return words, spans


def _best_leaf_match(anchor: str, leaves: list[dict[str, Any]], indexes: list[int]) -> tuple[float, float, int, int] | None:
    anchor_words = normalize_search(anchor).split()
    if not anchor_words:
        return None
    candidates: list[tuple[float, int, int]] = []
    target_length = len(anchor_words)
    lengths = range(max(3, int(target_length * 0.75)), max(4, int(target_length * 1.25)) + 1)
    for leaf_index in indexes:
        words, _ = _word_spans(leaves[leaf_index]["text"])
        for start in range(len(words)):
            for length in lengths:
                window = words[start:start + length]
                if len(window) < 3:
                    continue
                score = SequenceMatcher(None, anchor_words, window, autojunk=False).ratio()
                candidates.append((score, leaf_index, start))
    if not candidates:
        return None
    candidates.sort(reverse=True)
    best = candidates[0]
    runner_up = next((item for item in candidates[1:] if item[1:] != best[1:]), (0.0, -1, -1))
    return best[0], runner_up[0], best[1], best[2]


def align_boundary_map(
    *, boundary_path: Path, text_path: Path, output: Path, report_path: Path,
    minimum_score: float = 0.68, minimum_margin: float = 0.02,
    provisional_order: bool = False,
) -> dict[str, Any]:
    boundary_map = load_boundary_map(boundary_path, expected_work=json.loads(text_path.read_text(encoding="utf-8"))["title"])
    doc = json.loads(text_path.read_text(encoding="utf-8"))
    leaves = _source_leaves(doc)
    aligned: list[dict[str, Any]] = []
    aligned_positions: list[tuple[int, int] | None] = []
    results: list[dict[str, Any]] = []
    previous_leaf = 0
    for boundary_index, boundary in enumerate(boundary_map["boundaries"]):
        updated = json.loads(json.dumps(boundary, ensure_ascii=False))
        start = updated["start"]
        daf = _label_daf(str(updated.get("label") or updated.get("title") or ""))
        if daf:
            candidates = [index for index, leaf in enumerate(leaves) if leaf["daf"] == daf]
        else:
            candidates = list(range(previous_leaf, min(len(leaves), previous_leaf + 80)))
        match = _best_leaf_match(str(start["text"]), leaves, candidates)
        result: dict[str, Any] = {"boundary_id": updated["id"], "daf_hint": daf}
        if match is None:
            updated["status"] = "draft"
            result.update({"status": "unresolved", "reason": "no candidate text"})
            aligned_positions.append(None)
        else:
            score, runner_up, leaf_index, word_index = match
            words, spans = _word_spans(leaves[leaf_index]["text"])
            if boundary_index == 0 and start.get("include_segment_start"):
                # The first Menachmiyot heading may cite where the opening
                # Mishnah ends rather than where it begins (notably Yevamot,
                # whose opening Mishnah crosses from 2a into 2b).
                leaf_index = 0
                word_index = 0
                words, spans = _word_spans(leaves[leaf_index]["text"])
            elif start.get("include_segment_start"):
                word_index = 0
            anchor_end = min(len(words), word_index + 10)
            exact_anchor = leaves[leaf_index]["text"][spans[word_index][0]:spans[anchor_end - 1][1]]
            start["ref"] = leaves[leaf_index]["ref"]
            start["text"] = exact_anchor
            accepted = score >= minimum_score and (score - runner_up >= minimum_margin or daf is not None)
            updated["status"] = "provisional" if accepted else "draft"
            if accepted:
                previous_leaf = leaf_index
            result.update({
                "status": "aligned" if accepted else "needs_review",
                "ref": leaves[leaf_index]["ref"], "score": round(score, 4),
                "runner_up_score": round(runner_up, 4), "original_anchor": boundary["start"]["text"],
                "aligned_anchor": exact_anchor,
            })
            aligned_positions.append((leaf_index, word_index))
        aligned.append(updated)
        results.append(result)

    if provisional_order:
        # PDF column extraction can present headings out of reading order. For a
        # provisional corpus, source order is authoritative. Starts that resolve
        # to the same source position cannot form two non-empty units, so retain
        # the stronger match and report every collapsed draft explicitly.
        positioned = [
            (position, index, boundary, results[index])
            for index, (position, boundary) in enumerate(zip(aligned_positions, aligned))
            if position is not None and boundary["status"] == "provisional"
        ]
        positioned.sort(key=lambda item: (item[0], -float(item[3].get("score", 0)), item[1]))
        kept: list[tuple[tuple[int, int], int, dict[str, Any], dict[str, Any]]] = []
        seen_positions: set[tuple[int, int]] = set()
        for item in positioned:
            position, _, _, result = item
            if position in seen_positions:
                result["status"] = "duplicate_start"
                result["reason"] = "another draft boundary resolved to the same source position"
                continue
            seen_positions.add(position)
            kept.append(item)
        aligned = []
        for output_index, (_, _, boundary, result) in enumerate(kept, start=1):
            output_id = f"sugya-{output_index:04d}"
            result["output_boundary_id"] = output_id
            boundary["id"] = output_id
            aligned.append(boundary)
    boundary_map["boundaries"] = aligned
    summary = {
        "schema_version": 1,
        "work": boundary_map["work"],
        "total": len(results),
        "aligned": sum(result["status"] == "aligned" for result in results),
        "needs_review": sum(result["status"] != "aligned" for result in results),
        "output_boundaries": len(aligned),
        "provisional_source_order": provisional_order,
        "results": results,
    }
    write_json(output, boundary_map)
    write_json(report_path, summary)
    return summary


def _first_source_line(lines: list[str], start: int) -> str | None:
    for raw in lines[start:start + 18]:
        line = SPACE_RE.sub(" ", strip_controls(raw)).strip()
        if not line or not HEBREW_RE.search(line):
            continue
        if "מחברות מנחמיות" in line or "תלמוד בבלי מסכת" in line:
            continue
        if TRAILING_LINE_NUMBER_RE.search(line):
            text = TRAILING_LINE_NUMBER_RE.sub("", line).strip()
            if len(normalize_search(text).split()) >= 3:
                return text
    return None


def _first_context_line(lines: list[str], start: int) -> str | None:
    for raw in lines[start:start + 18]:
        line = SPACE_RE.sub(" ", strip_controls(raw)).strip()
        if not line or not HEBREW_RE.search(line):
            continue
        if line.startswith("[") or "מחברות מנחמיות" in line or "תלמוד בבלי מסכת" in line:
            continue
        if SUGYA_HEADING_RE.search(line) or MISHNAH_HEADING_RE.search(line):
            return None
        text = TRAILING_LINE_NUMBER_RE.sub("", line).strip()
        if len(normalize_search(text).split()) >= 3:
            return text
    return None


def extract_menachmiyot(
    *, pdf: Path, output: Path, work: str, source_title: str, source_url: str,
    license_name: str = "unknown",
) -> dict[str, Any]:
    """Create a draft boundary map from a Menachmiyot PDF.

    PDF extraction is deliberately only a draft step. Preparation accepts maps only
    after each boundary is marked reviewed and its anchor matches the base text.
    """
    if not pdf.exists():
        raise FileNotFoundError(pdf)
    with tempfile.TemporaryDirectory() as directory:
        text_path = Path(directory) / "source.txt"
        try:
            subprocess.run(
                ["pdftotext", "-layout", str(pdf), str(text_path)],
                check=True, capture_output=True, text=True,
            )
        except FileNotFoundError as exc:
            raise RuntimeError("pdftotext is required to extract a boundary draft") from exc
        except subprocess.CalledProcessError as exc:
            raise RuntimeError(f"pdftotext failed: {exc.stderr.strip()}") from exc
        raw_text = text_path.read_text(encoding="utf-8")

    lines = raw_text.splitlines()
    boundaries: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    pending_context: str | None = None
    for index, raw in enumerate(lines):
        heading = SPACE_RE.sub(" ", strip_controls(raw)).strip()
        if MISHNAH_HEADING_RE.search(heading) and "...." not in heading:
            pending_context = _first_context_line(lines, index + 1)
            continue
        numbered = NUMBERED_SUGYA_RE.search(heading)
        if (not numbered and not BRACKET_HEADING_RE.search(heading)) or "...." in heading:
            continue
        if numbered:
            suffix = numbered.group(2) or ""
            # Letter-suffixed headings (5א, 5ב, ...) are sub-sugyot. The
            # parent numbered sugya is the retrieval unit for this corpus.
            if suffix:
                continue
        anchor = pending_context or _first_source_line(lines, index + 1)
        if not anchor:
            continue
        key = (normalize_search(heading), normalize_search(anchor))
        if key in seen:
            continue
        seen.add(key)
        start_value: dict[str, Any] = {"text": anchor}
        if pending_context:
            start_value["include_segment_start"] = True
        boundaries.append({
            "id": f"sugya-{len(boundaries) + 1:04d}",
            "label": heading,
            "title": heading,
            "status": "draft",
            "start": start_value,
        })
        pending_context = None

    result = {
        "schema_version": 1,
        "work": work,
        "unit_type": "sugya",
        "hierarchy_level": "top_level",
        "boundary_source": {
            "title": source_title,
            "url": source_url,
            "license": license_name,
            "license_review": {"status": "pending", "note": ""},
        },
        "boundaries": boundaries,
    }
    write_json(output, result)
    return result


def load_boundary_map(path: Path, *, expected_work: str) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict) or value.get("schema_version") != 1:
        raise ValueError(f"unsupported boundary map: {path}")
    if value.get("work") != expected_work or value.get("unit_type") != "sugya":
        raise ValueError(f"boundary map does not describe {expected_work}: {path}")
    boundaries = value.get("boundaries")
    if not isinstance(boundaries, list) or not boundaries:
        raise ValueError(f"boundary map has no boundaries: {path}")
    source = value.get("boundary_source")
    if not isinstance(source, dict) or not all(isinstance(source.get(key), str) and source[key] for key in ("title", "url", "license")):
        raise ValueError(f"boundary map has incomplete source provenance: {path}")
    if not isinstance(source.get("license_review"), dict):
        raise ValueError(f"boundary map has no license review: {path}")
    identifiers: list[str] = []
    for index, boundary in enumerate(boundaries):
        if not isinstance(boundary, dict):
            raise ValueError(f"boundaries[{index}] must be an object: {path}")
        identifier = boundary.get("id")
        start = boundary.get("start")
        if not isinstance(identifier, str) or not identifier:
            raise ValueError(f"boundaries[{index}].id is required: {path}")
        if boundary.get("status") not in {"draft", "provisional", "reviewed"}:
            raise ValueError(f"boundaries[{index}].status is invalid: {path}")
        if not isinstance(start, dict) or not isinstance(start.get("text"), str) or not start["text"].strip():
            raise ValueError(f"boundaries[{index}].start.text is required: {path}")
        identifiers.append(identifier)
    if len(set(identifiers)) != len(identifiers):
        raise ValueError(f"boundary IDs must be unique: {path}")
    return value
