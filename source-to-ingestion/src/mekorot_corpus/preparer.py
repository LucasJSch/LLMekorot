from __future__ import annotations

from pathlib import Path
from typing import Any, Iterator

from .boundaries import _word_spans, load_boundary_map, normalize_search, normalized_with_offsets
from .cleaning import clean_text
from .constants import CORPORA, SCHEMA_VERSION, TRANSFORMATION_VERSION
from .util import read_json, safe_name, sha256_bytes, stable_token, utc_now, write_json, write_jsonl


UNIT_TYPES = {"mishnah": "mishnah", "tosefta": "tosefta_unit", "bavli": "sugya", "yerushalmi": "passage"}


def _daf(index: int) -> str:
    if index < 2:
        return f"index-{index + 1}"
    daf = index // 2 + 1
    side = "a" if index % 2 == 0 else "b"
    return f"{daf}{side}"


def _address(corpus: str, indexes: tuple[int, ...]) -> tuple[str, str]:
    one_based = tuple(index + 1 for index in indexes)
    if corpus == "bavli":
        daf = _daf(indexes[0])
        leaf = f"{daf}:{one_based[1]}" if len(indexes) > 1 else daf
        return leaf, daf
    address = ":".join(str(value) for value in one_based)
    parent = ":".join(str(value) for value in one_based[:-1]) or address
    return address, parent


def _leaves(value: Any, indexes: tuple[int, ...] = ()) -> Iterator[tuple[tuple[int, ...], Any]]:
    if isinstance(value, list):
        if not value:
            yield indexes, None
            return
        for index, child in enumerate(value):
            yield from _leaves(child, indexes + (index,))
        return
    yield indexes, value


def _display_title(doc: dict[str, Any]) -> str:
    return str(doc.get("heTitle") or doc.get("title"))


def _resolve_start(boundary: dict[str, Any], leaves: list[dict[str, Any]]) -> tuple[int, int]:
    start = boundary.get("start")
    if not isinstance(start, dict) or not isinstance(start.get("text"), str) or not start["text"].strip():
        raise ValueError(f"boundary {boundary.get('id')} needs start.text")
    anchor = normalize_search(start["text"])
    requested_ref = start.get("ref")
    word_index = start.get("word_index")
    if word_index is not None:
        if not isinstance(requested_ref, str) or not requested_ref:
            raise ValueError(f"boundary {boundary.get('id')} with word_index needs start.ref")
        if not isinstance(word_index, int) or word_index < 0:
            raise ValueError(f"boundary {boundary.get('id')} has an invalid word_index")
        requested = [
            (leaf_index, leaf) for leaf_index, leaf in enumerate(leaves)
            if requested_ref in {leaf["source_ref"], leaf["ref"]}
        ]
        if len(requested) != 1:
            raise ValueError(f"boundary {boundary.get('id')} ref matched {len(requested)} passages")
        leaf_index, leaf = requested[0]
        words, spans = _word_spans(leaf["text"])
        if word_index >= len(words):
            raise ValueError(f"boundary {boundary.get('id')} word_index is outside its passage")
        offset = spans[word_index][0]
        if normalize_search(leaf["text"][offset:]).find(anchor) != 0:
            raise ValueError(f"boundary {boundary.get('id')} anchor does not match its word_index")
        return leaf_index, offset
    if len(anchor) < 8:
        raise ValueError(f"boundary {boundary.get('id')} has an anchor that is too short")
    matches: list[tuple[int, int]] = []
    for leaf_index, leaf in enumerate(leaves):
        if requested_ref and requested_ref not in {leaf["source_ref"], leaf["ref"]}:
            continue
        normalized, offsets = normalized_with_offsets(leaf["text"])
        cursor = 0
        while True:
            found = normalized.find(anchor, cursor)
            if found < 0:
                break
            offset = 0 if start.get("include_segment_start") else offsets[found]
            matches.append((leaf_index, offset))
            cursor = found + 1
    if len(matches) != 1:
        raise ValueError(f"boundary {boundary.get('id')} anchor matched {len(matches)} locations")
    return matches[0]


def _slice_sugya(leaves: list[dict[str, Any]], start: tuple[int, int], end: tuple[int, int]) -> list[dict[str, str]]:
    start_leaf, start_offset = start
    end_leaf, end_offset = end
    segments: list[dict[str, str]] = []
    for index in range(start_leaf, end_leaf + 1):
        leaf = leaves[index]
        left = start_offset if index == start_leaf else 0
        right = end_offset if index == end_leaf else len(leaf["text"])
        text = leaf["text"][left:right].strip()
        if text:
            segments.append({"ref": leaf["ref"], "text": text})
    return segments


def _prepare_sugyot(entry: dict[str, Any], doc: dict[str, Any], leaves: list[dict[str, Any]], raw_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    metadata = entry.get("boundary_map")
    if not isinstance(metadata, dict):
        return [], [{"code": "missing_boundary_map", "message": "Bavli requires a boundary map"}]
    path = raw_dir / metadata["path"]
    if sha256_bytes(path.read_bytes()) != metadata["sha256"]:
        raise ValueError(f"boundary-map checksum mismatch: {path}")
    boundary_map = load_boundary_map(path, expected_work=entry["title"])
    boundaries = boundary_map["boundaries"]
    source = boundary_map["boundary_source"]
    ground_truth = source.get("authority") == "ground_truth"
    issues: list[dict[str, Any]] = []
    if ground_truth:
        if source.get("scope") != "top_level_numbered_sugyot":
            issues.append({
                "code": "boundary_scope",
                "message": "ground-truth boundary scope must be top_level_numbered_sugyot",
            })
        expected_count = source.get("expected_boundary_count")
        if not isinstance(expected_count, int) or expected_count < 1 or len(boundaries) != expected_count:
            issues.append({
                "code": "boundary_count",
                "expected": expected_count,
                "actual": len(boundaries),
            })
    starts: list[tuple[int, int]] = []
    for boundary in boundaries:
        if ground_truth and boundary.get("status") != "reviewed":
            issues.append({
                "code": "unreviewed_ground_truth_boundary",
                "boundary_id": boundary.get("id"),
            })
        elif not ground_truth and boundary.get("status") not in {"provisional", "reviewed"}:
            issues.append({"code": "unreviewed_boundary", "boundary_id": boundary.get("id")})
        try:
            starts.append(_resolve_start(boundary, leaves))
        except ValueError as exc:
            issues.append({"code": "boundary_alignment", "boundary_id": boundary.get("id"), "message": str(exc)})
    if issues:
        return [], issues
    if starts != sorted(starts) or len(set(starts)) != len(starts):
        return [], [{"code": "boundary_order", "message": "boundaries must resolve to unique increasing positions"}]
    if starts[0] != (0, 0):
        return [], [{"code": "leading_gap", "message": "first boundary does not begin at the first nonempty passage"}]

    final_end = (len(leaves) - 1, len(leaves[-1]["text"]))
    rows: list[dict[str, Any]] = []
    for index, (boundary, start) in enumerate(zip(boundaries, starts)):
        end = starts[index + 1] if index + 1 < len(starts) else final_end
        segments = _slice_sugya(leaves, start, end)
        if not segments:
            issues.append({"code": "empty_sugya", "boundary_id": boundary.get("id")})
            continue
        first_ref, last_ref = segments[0]["ref"], segments[-1]["ref"]
        display_ref = first_ref if first_ref == last_ref else f"{first_ref}–{last_ref}"
        content = "\n".join(segment["text"] for segment in segments)
        boundary_id = str(boundary["id"])
        rows.append({
            "schema_version": SCHEMA_VERSION,
            "id": f"bavli.{stable_token(entry['title'], entry['version_title'], boundary_id)}",
            "corpus": "bavli",
            "work": _display_title(doc),
            "edition": entry["version_title"],
            "unit_type": "sugya",
            "ref": display_ref,
            "source_ref": f"{entry['title']} {boundary_id}",
            "parent_ref": str(boundary.get("parent_id") or entry["title"]),
            "order": index + 1,
            "segments": segments,
            "provenance_id": entry["provenance_id"],
            "content_sha256": sha256_bytes(content.encode("utf-8")),
            "boundary": {
                "id": boundary_id,
                "title": str(boundary.get("title") or boundary.get("label") or boundary_id),
                "status": str(boundary["status"]),
                "source_title": str(source.get("title") or ""),
                "source_url": str(source.get("url") or ""),
                "source_sha256": metadata["sha256"],
                "start": {"ref": leaves[start[0]]["source_ref"], "offset": start[1]},
                "end": {"ref": leaves[end[0]]["source_ref"], "offset": end[1]},
                **({
                    "authority": "ground_truth",
                    "scope": str(source["scope"]),
                } if ground_truth else {}),
            },
        })
    return rows, issues


def prepare(*, root: Path, snapshot: str) -> dict[str, Any]:
    download_report_path = root / "reports" / snapshot / "download.json"
    if not download_report_path.exists():
        raise FileNotFoundError(f"download report not found: {download_report_path}")
    download_report = read_json(download_report_path)
    raw_dir = root / "raw" / snapshot
    prepared_dir = root / "prepared" / snapshot
    works_report = []

    for entry in download_report.get("works", []):
        corpus = entry.get("corpus")
        if corpus not in CORPORA:
            raise ValueError(f"unsupported corpus: {corpus}")
        text_path = raw_dir / entry["text"]["path"]
        if sha256_bytes(text_path.read_bytes()) != entry["text"]["sha256"]:
            raise ValueError(f"raw checksum mismatch: {text_path}")
        doc = read_json(text_path)
        text_tree = doc.get("text")
        if not isinstance(text_tree, list):
            raise ValueError(f"text must be an array: {entry['title']}")
        section_names = doc.get("sectionNames")
        if not isinstance(section_names, list) or not section_names:
            raise ValueError(f"sectionNames missing: {entry['title']}")
        if not entry.get("schema"):
            raise ValueError(f"archived schema missing: {entry['title']}")
        schema_path = raw_dir / entry["schema"]["path"]
        if sha256_bytes(schema_path.read_bytes()) != entry["schema"]["sha256"]:
            raise ValueError(f"schema checksum mismatch: {schema_path}")
        schema_doc = read_json(schema_path)
        schema_node = schema_doc.get("schema") if isinstance(schema_doc.get("schema"), dict) else {}
        schema_sections = schema_node.get("sectionNames", schema_doc.get("sectionNames"))
        schema_depth = schema_node.get("depth", schema_doc.get("depth"))
        if schema_doc.get("title") != doc.get("title"):
            raise ValueError(f"schema title mismatch: {entry['title']}")
        if schema_sections != section_names or schema_depth != len(section_names):
            raise ValueError(f"schema address dimensions do not match text: {entry['title']}")

        output_rows: list[dict[str, Any]] = []
        issues: list[dict[str, Any]] = []
        cleaned_leaves: list[dict[str, Any]] = []
        order = 0
        for indexes, raw in _leaves(text_tree):
            if not indexes:
                issues.append({"code": "invalid_root", "message": "text has no address dimensions"})
                continue
            address, parent_address = _address(corpus, indexes)
            source_ref = f"{entry['title']} {address}"
            display_ref = f"{_display_title(doc)} {address}"
            if raw is None or raw == "":
                issues.append({"code": "empty_position", "source_ref": source_ref, "indexes": list(indexes)})
                continue
            if not isinstance(raw, str):
                issues.append({"code": "non_text_leaf", "source_ref": source_ref, "type": type(raw).__name__})
                continue
            cleaned, unknown_tags = clean_text(raw)
            if unknown_tags:
                issues.append({"code": "unknown_markup", "source_ref": source_ref, "tags": unknown_tags})
                continue
            if not cleaned:
                issues.append({"code": "empty_after_cleaning", "source_ref": source_ref})
                continue
            order += 1
            cleaned_leaves.append({"source_ref": source_ref, "ref": display_ref, "text": cleaned})
            if corpus == "bavli":
                continue
            canonical = (corpus, entry["title"], entry["version_title"], source_ref)
            record_id = f"{corpus}.{stable_token(*canonical)}"
            output_rows.append({
                "schema_version": SCHEMA_VERSION,
                "id": record_id,
                "corpus": corpus,
                "work": _display_title(doc),
                "edition": entry["version_title"],
                "unit_type": UNIT_TYPES[corpus],
                "ref": display_ref,
                "source_ref": source_ref,
                "parent_ref": f"{entry['title']} {parent_address}",
                "order": order,
                "segments": [{"ref": display_ref, "text": cleaned}],
                "provenance_id": entry["provenance_id"],
                "content_sha256": sha256_bytes(cleaned.encode("utf-8")),
            })

        if corpus == "bavli" and not any(issue["code"] not in {"empty_position"} for issue in issues):
            output_rows, boundary_issues = _prepare_sugyot(entry, doc, cleaned_leaves, raw_dir)
            issues.extend(boundary_issues)

        filename = safe_name(f"{entry['corpus']}-{entry['title']}-{entry['version_title']}") + ".jsonl"
        output_path = prepared_dir / filename
        write_jsonl(output_path, output_rows)
        works_report.append({
            "provenance_id": entry["provenance_id"],
            "corpus": corpus,
            "title": entry["title"],
            "version_title": entry["version_title"],
            "license": entry.get("license"),
            "license_resolved": bool(entry.get("license_resolved")),
            "output": str(output_path.relative_to(prepared_dir)),
            "output_sha256": sha256_bytes(output_path.read_bytes()),
            "record_count": len(output_rows),
            "issues": issues,
            "blocking_issue_count": sum(issue["code"] != "empty_position" for issue in issues),
        })

    report = {
        "schema_version": 1,
        "transformation_version": TRANSFORMATION_VERSION,
        "snapshot": snapshot,
        "created_at": utc_now(),
        "works": works_report,
        "complete": all(work["record_count"] > 0 and work["blocking_issue_count"] == 0 for work in works_report),
    }
    write_json(root / "reports" / snapshot / "prepare.json", report)
    return report
