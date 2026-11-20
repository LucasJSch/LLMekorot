from __future__ import annotations

from pathlib import Path
from typing import Any, Iterator

from .cleaning import clean_text
from .constants import CORPORA, SCHEMA_VERSION, TRANSFORMATION_VERSION
from .util import read_json, safe_name, sha256_bytes, stable_token, utc_now, write_json, write_jsonl


UNIT_TYPES = {"mishnah": "mishnah", "tosefta": "tosefta_unit", "bavli": "passage", "yerushalmi": "passage"}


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
