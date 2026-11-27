from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any

from .constants import CORPORA, SCHEMA_VERSION
from .util import load_jsonl, read_json, sha256_bytes, utc_now, write_json


REQUIRED = {
    "schema_version", "id", "corpus", "work", "edition", "unit_type", "ref",
    "source_ref", "parent_ref", "order", "segments", "provenance_id", "content_sha256",
}
EXPECTED_UNITS = {"mishnah": "mishnah", "tosefta": "tosefta_unit", "bavli": "sugya", "yerushalmi": "passage"}


def record_errors(record: dict[str, Any]) -> list[str]:
    errors = []
    missing = sorted(REQUIRED - record.keys())
    if missing:
        errors.append("missing fields: " + ", ".join(missing))
        return errors
    corpus = record["corpus"]
    if record["schema_version"] != SCHEMA_VERSION:
        errors.append("unsupported schema_version")
    if corpus not in CORPORA:
        errors.append("unsupported corpus")
    elif record["unit_type"] != EXPECTED_UNITS[corpus]:
        errors.append("unit_type does not match corpus")
    if corpus == "bavli":
        boundary = record.get("boundary")
        if not isinstance(boundary, dict) or not all(boundary.get(key) for key in ("id", "title", "status", "source_title", "source_url", "source_sha256")):
            errors.append("Bavli sugya requires boundary provenance")
        elif boundary["status"] not in {"provisional", "reviewed"}:
            errors.append("Bavli boundary status must be provisional or reviewed")
        elif boundary.get("authority") == "ground_truth" and (
            boundary["status"] != "reviewed"
            or boundary.get("scope") != "top_level_numbered_sugyot"
        ):
            errors.append("ground-truth Bavli boundary must be reviewed with top-level numbered scope")
    if not isinstance(record["order"], int) or record["order"] < 1:
        errors.append("order must be a positive integer")
    segments = record["segments"]
    if not isinstance(segments, list) or not segments:
        errors.append("segments must be a nonempty array")
    else:
        for segment in segments:
            if not isinstance(segment, dict) or not isinstance(segment.get("ref"), str) or not segment.get("ref"):
                errors.append("segment ref must be nonempty")
            if not isinstance(segment, dict) or not isinstance(segment.get("text"), str) or not segment.get("text"):
                errors.append("segment text must be nonempty")
        content = "\n".join(segment.get("text", "") for segment in segments if isinstance(segment, dict))
        if sha256_bytes(content.encode("utf-8")) != record["content_sha256"]:
            errors.append("content_sha256 mismatch")
    return errors


def validate(*, root: Path, snapshot: str) -> dict[str, Any]:
    prepare_path = root / "reports" / snapshot / "prepare.json"
    download_path = root / "reports" / snapshot / "download.json"
    if not prepare_path.exists() or not download_path.exists():
        raise FileNotFoundError("download and prepare reports are required")
    prep = read_json(prepare_path)
    download = read_json(download_path)
    provenance = {work["provenance_id"]: work for work in download.get("works", [])}
    all_ids: list[str] = []
    validated_works = []

    for work in prep.get("works", []):
        path = root / "prepared" / snapshot / work["output"]
        errors: list[dict[str, Any]] = []
        if not path.exists() or sha256_bytes(path.read_bytes()) != work["output_sha256"]:
            errors.append({"code": "file_checksum", "message": "prepared file missing or changed"})
            rows = []
        else:
            rows = load_jsonl(path)
        for line_number, row in enumerate(rows, 1):
            for message in record_errors(row):
                errors.append({"code": "record", "line": line_number, "message": message})
            if row.get("provenance_id") != work["provenance_id"]:
                errors.append({"code": "provenance", "line": line_number, "message": "provenance_id mismatch"})
            all_ids.append(str(row.get("id")))
        prov = provenance.get(work["provenance_id"])
        if not prov:
            errors.append({"code": "provenance", "message": "download provenance missing"})
        elif not prov.get("license_resolved"):
            errors.append({"code": "license", "message": f"license unresolved: {prov.get('license')}"})
        if prov and work["corpus"] == "bavli":
            boundary_meta = prov.get("boundary_map")
            if not isinstance(boundary_meta, dict) or not boundary_meta.get("license_resolved"):
                errors.append({"code": "boundary_license", "message": "boundary-map reuse rights are unresolved"})
        if work.get("blocking_issue_count"):
            errors.append({"code": "preparation", "message": f"{work['blocking_issue_count']} blocking preparation issue(s)"})
        if len(rows) != work.get("record_count"):
            errors.append({"code": "count", "message": "record count does not match prepare report"})
        validated_works.append({**{k: work[k] for k in ("provenance_id", "corpus", "title", "version_title", "output", "record_count")}, "errors": errors, "valid": not errors})

    duplicates = sorted(value for value, count in Counter(all_ids).items() if count > 1)
    if duplicates:
        for work in validated_works:
            work["valid"] = False
            work["errors"].append({"code": "duplicate_id", "message": f"duplicate IDs exist in snapshot ({len(duplicates)})"})
    report = {
        "schema_version": 1,
        "snapshot": snapshot,
        "created_at": utc_now(),
        "works": validated_works,
        "duplicate_ids": duplicates,
        "valid": bool(validated_works) and all(work["valid"] for work in validated_works),
    }
    write_json(root / "reports" / snapshot / "validate.json", report)
    return report

