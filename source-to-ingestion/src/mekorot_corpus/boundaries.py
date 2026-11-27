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
NUMBERED_SUGYA_RE = re.compile(r"סוגי[אה]\s*\[?\s*(?:(\d+)([א-ת]?)\s*)?:\s*(\d+)?")
BRACKET_HEADING_RE = re.compile(r"^\[\s*\d+\s*\]")
SUGYA_HEADING_RE = re.compile(r"(?:סוגי[אה]\s*(?:\d+[א-ת]?\s*)?:\s*\d*[א-ת]?|^\[\s*\d+\s*\])")
HEBREW_RE = re.compile(r"[א-ת]")
MISHNAH_HEADING_RE = re.compile(r"^(?:\[משנה\b|פרק\s+.+משנה\b)")
WORD_RE = re.compile(r"[0-9A-Za-zא-ת]+")
DAF_RE = re.compile(r"([א-ת][א-ת\u05f3\u05f4\"']*)\s+ע[\u05f4\"]?([אב])")
SHORT_DAF_SIDE_RE = re.compile(r"[-–]\s*ע[\u05f4\"]?([אב])")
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


def _label_dafs(label: str) -> list[str]:
    scope = label
    for parenthetical in reversed(re.findall(r"\(([^()]*)\)", label)):
        if DAF_RE.search(parenthetical):
            scope = parenthetical
            break
    matches = list(DAF_RE.finditer(scope))
    if not matches:
        return []
    dafs: list[str] = []
    for match in matches:
        number = _hebrew_number(match.group(1))
        if number:
            dafs.append(f"{number}{'a' if match.group(2) == 'א' else 'b'}")
    if len(matches) == 1:
        number = _hebrew_number(matches[0].group(1))
        for side in SHORT_DAF_SIDE_RE.findall(scope):
            dafs.append(f"{number}{'a' if side == 'א' else 'b'}")
    return list(dict.fromkeys(dafs))


def _label_daf(label: str) -> str | None:
    dafs = _label_dafs(label)
    return dafs[0] if dafs else None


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


def _ranked_leaf_matches(
    anchor: str, leaves: list[dict[str, Any]], indexes: list[int], *, limit: int = 5,
) -> list[dict[str, Any]]:
    anchor_words = normalize_search(anchor).split()
    if not anchor_words:
        return []
    candidates: dict[tuple[int, int], float] = {}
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
                key = (leaf_index, start)
                candidates[key] = max(score, candidates.get(key, 0.0))
    ranked: list[dict[str, Any]] = []
    for (leaf_index, word_index), score in sorted(
        candidates.items(), key=lambda item: (-item[1], item[0][0], item[0][1]),
    )[:limit]:
        words, spans = _word_spans(leaves[leaf_index]["text"])
        anchor_end = min(len(words), word_index + max(3, min(10, target_length)))
        text = leaves[leaf_index]["text"][spans[word_index][0]:spans[anchor_end - 1][1]]
        ranked.append({
            "ref": leaves[leaf_index]["ref"],
            "text": text,
            "score": round(score, 4),
            "leaf_index": leaf_index,
            "word_index": word_index,
        })
    return ranked


def align_boundary_map(
    *, boundary_path: Path, text_path: Path, output: Path, report_path: Path,
    minimum_score: float = 0.68, minimum_margin: float = 0.02,
    ground_truth: bool = False,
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
        dafs = _label_dafs(str(updated.get("label") or updated.get("title") or ""))
        daf = dafs[0] if dafs else None
        if dafs:
            candidates = [index for index, leaf in enumerate(leaves) if leaf["daf"] in dafs]
        else:
            candidates = list(range(previous_leaf, min(len(leaves), previous_leaf + 80)))
        matches = _ranked_leaf_matches(str(start["text"]), leaves, candidates)
        result: dict[str, Any] = {"boundary_id": updated["id"], "daf_hint": daf, "daf_hints": dafs}
        if not matches:
            updated["status"] = "draft"
            result.update({"status": "unresolved", "reason": "no candidate text", "candidates": []})
            aligned_positions.append(None)
        else:
            best = matches[0]
            score = float(best["score"])
            runner_up = float(matches[1]["score"]) if len(matches) > 1 else 0.0
            leaf_index = int(best["leaf_index"])
            word_index = int(best["word_index"])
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
                "aligned_anchor": exact_anchor, "candidates": matches,
            })
            aligned_positions.append((leaf_index, word_index))
        aligned.append(updated)
        results.append(result)

    if ground_truth:
        positions: dict[tuple[int, int], list[int]] = {}
        for index, position in enumerate(aligned_positions):
            if position is not None:
                positions.setdefault(position, []).append(index)
        for indexes in positions.values():
            if len(indexes) < 2:
                continue
            identifiers = [aligned[index]["id"] for index in indexes]
            for index in indexes:
                aligned[index]["status"] = "draft"
                results[index]["status"] = "collision"
                results[index]["reason"] = "multiple ground-truth boundaries selected the same source position"
                results[index]["collides_with"] = [identifier for identifier in identifiers if identifier != aligned[index]["id"]]
        for index in range(1, len(aligned_positions)):
            previous = aligned_positions[index - 1]
            current = aligned_positions[index]
            if previous is None or current is None or current >= previous:
                continue
            for affected in (index - 1, index):
                if results[affected]["status"] == "collision":
                    continue
                aligned[affected]["status"] = "draft"
                results[affected]["status"] = "out_of_order"
                results[affected]["reason"] = "ground-truth boundary starts are not in source order"
    boundary_map["boundaries"] = aligned
    summary = {
        "schema_version": 1,
        "work": boundary_map["work"],
        "total": len(results),
        "aligned": sum(result["status"] == "aligned" for result in results),
        "needs_review": sum(result["status"] != "aligned" for result in results),
        "output_boundaries": len(aligned),
        "ground_truth": ground_truth,
        "results": results,
    }
    write_json(output, boundary_map)
    write_json(report_path, summary)
    return summary


def finalize_boundary_map(
    *, boundary_path: Path, text_path: Path, decisions_path: Path,
    output: Path, report_path: Path,
) -> dict[str, Any]:
    """Apply explicit human review decisions and emit a strictly ordered map.

    A decision is required for every Menachmiyot boundary. This makes the
    transition to ``reviewed`` auditable and prevents a fuzzy alignment from
    becoming final merely because it exceeded an automatic score threshold.
    """
    doc = json.loads(text_path.read_text(encoding="utf-8"))
    work = str(doc.get("title") or "")
    boundary_map = load_boundary_map(boundary_path, expected_work=work)
    decisions_doc = json.loads(decisions_path.read_text(encoding="utf-8"))
    if not isinstance(decisions_doc, dict) or decisions_doc.get("schema_version") != 1:
        raise ValueError(f"unsupported review decisions: {decisions_path}")
    if decisions_doc.get("work") != work:
        raise ValueError(f"review decisions do not describe {work}: {decisions_path}")
    raw_decisions = decisions_doc.get("decisions")
    if not isinstance(raw_decisions, list):
        raise ValueError(f"review decisions must be a list: {decisions_path}")

    decisions: dict[str, dict[str, Any]] = {}
    for index, decision in enumerate(raw_decisions):
        if not isinstance(decision, dict):
            raise ValueError(f"decisions[{index}] must be an object: {decisions_path}")
        identifier = decision.get("boundary_id")
        ref = decision.get("ref")
        word_index = decision.get("word_index")
        reason = decision.get("reason")
        if not isinstance(identifier, str) or not identifier:
            raise ValueError(f"decisions[{index}].boundary_id is required: {decisions_path}")
        if identifier in decisions:
            raise ValueError(f"duplicate review decision for {identifier}: {decisions_path}")
        if not isinstance(ref, str) or not ref:
            raise ValueError(f"decisions[{index}].ref is required: {decisions_path}")
        if not isinstance(word_index, int) or word_index < 0:
            raise ValueError(f"decisions[{index}].word_index must be a nonnegative integer: {decisions_path}")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"decisions[{index}].reason is required: {decisions_path}")
        decisions[identifier] = decision

    boundaries = boundary_map["boundaries"]
    boundary_ids = {boundary["id"] for boundary in boundaries}
    missing = sorted(boundary_ids - decisions.keys())
    unknown = sorted(decisions.keys() - boundary_ids)
    if missing:
        raise ValueError(f"missing review decisions for: {', '.join(missing)}")
    if unknown:
        raise ValueError(f"review decisions reference unknown boundaries: {', '.join(unknown)}")

    leaves = _source_leaves(doc)
    leaves_by_ref = {leaf["ref"]: (index, leaf) for index, leaf in enumerate(leaves)}
    resolved: list[tuple[tuple[int, int], dict[str, Any], dict[str, Any]]] = []
    audit: list[dict[str, Any]] = []
    for boundary in boundaries:
        decision = decisions[boundary["id"]]
        selected = leaves_by_ref.get(decision["ref"])
        if selected is None:
            raise ValueError(f"review decision for {boundary['id']} uses unknown ref: {decision['ref']}")
        leaf_index, leaf = selected
        words, spans = _word_spans(leaf["text"])
        word_index = decision["word_index"]
        if word_index >= len(words):
            raise ValueError(
                f"review decision for {boundary['id']} uses word index {word_index} "
                f"outside {decision['ref']}"
            )
        anchor_end = min(len(words), word_index + 10)
        exact_anchor = leaf["text"][spans[word_index][0]:spans[anchor_end - 1][1]]
        updated = json.loads(json.dumps(boundary, ensure_ascii=False))
        original_start = json.loads(json.dumps(updated["start"], ensure_ascii=False))
        updated["start"] = {
            "ref": decision["ref"],
            "text": exact_anchor,
            "word_index": word_index,
        }
        updated["status"] = "reviewed"
        position = (leaf_index, word_index)
        resolved.append((position, updated, decision))
        audit.append({
            "boundary_id": boundary["id"],
            "original_start": original_start,
            "selected_start": updated["start"],
            "word_index": word_index,
            "reason": decision["reason"],
        })

    positions = [position for position, _, _ in resolved]
    if len(set(positions)) != len(positions):
        duplicates = sorted(position for position in set(positions) if positions.count(position) > 1)
        raise ValueError(f"review decisions contain duplicate source positions: {duplicates}")
    resolved.sort(key=lambda item: item[0])
    if resolved[0][0] != (0, 0):
        raise ValueError(f"first reviewed boundary must begin at the first source passage, got {resolved[0][0]}")

    ordered_ids = [item[1]["id"] for item in resolved]
    audit_by_id = {item["boundary_id"]: item for item in audit}
    boundary_map["boundaries"] = [item[1] for item in resolved]
    boundary_map["boundary_source"].update({
        "authority": "ground_truth",
        "scope": "top_level_numbered_sugyot",
        "expected_boundary_count": len(resolved),
    })
    summary = {
        "schema_version": 1,
        "work": work,
        "input_count": len(boundaries),
        "reviewed": len(resolved),
        "unresolved": 0,
        "collision_count": 0,
        "reordered": ordered_ids != [boundary["id"] for boundary in boundaries],
        "decisions": [audit_by_id[identifier] for identifier in ordered_ids],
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
    # Menachmiyot PDFs begin with a detailed table of contents whose sugya
    # headings duplicate the headings in the edition body. The first undotted
    # Mishnah heading reliably marks the body in both selected editions.
    for body_start, raw in enumerate(lines):
        heading = SPACE_RE.sub(" ", strip_controls(raw)).strip()
        if MISHNAH_HEADING_RE.search(heading) and "...." not in heading:
            lines = lines[body_start:]
            break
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
