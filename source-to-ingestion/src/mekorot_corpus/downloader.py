from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .net import fetch
from .boundaries import load_boundary_map
from .util import atomic_write, read_json, safe_name, sha256_bytes, utc_now, write_json


UNKNOWN_LICENSES = {"", "unknown", "none", "null", "n/a"}


def provenance_id(work: dict[str, Any]) -> str:
    return safe_name(f"{work['corpus']}-{work['title']}-{work['version_title']}")


def _selected_works(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    works = manifest.get("works")
    if not isinstance(works, list) or not works:
        raise ValueError("selection manifest has no works")
    selected = []
    for index, work in enumerate(works):
        if not isinstance(work, dict):
            raise ValueError(f"works[{index}] must be an object")
        if work.get("version_title") is None and work.get("json_url") is None:
            continue
        for field in ("corpus", "title", "version_title", "json_url"):
            if not work.get(field):
                raise ValueError(f"works[{index}].{field} is required for a selected work")
        if str(work["version_title"]).lower() == "merged" or str(work["json_url"]).endswith("/merged.json"):
            raise ValueError(f"merged editions are prohibited: {work['title']}")
        selected.append(work)
    if not selected:
        raise ValueError("selection manifest contains no selected works")
    return selected


def download(*, manifest_path: Path, root: Path, snapshot: str, attempts: int, timeout: float) -> dict[str, Any]:
    manifest = read_json(manifest_path)
    works = _selected_works(manifest)
    snapshot_dir = root / "raw" / snapshot
    report_path = root / "reports" / snapshot / "download.json"
    if report_path.exists():
        old = read_json(report_path)
        if old.get("manifest_sha256") != sha256_bytes(manifest_path.read_bytes()):
            raise FileExistsError(f"snapshot {snapshot!r} already belongs to a different manifest")

    entries = []
    for work in works:
        pid = provenance_id(work)
        item_dir = snapshot_dir / "items" / pid
        text_path = item_dir / "text.json"
        schema_path = item_dir / "schema.json"
        if text_path.exists():
            body = text_path.read_bytes()
            text_response = None
        else:
            text_response = fetch(str(work["json_url"]), attempts=attempts, timeout=timeout)
            body = text_response.body
            json.loads(body)
            atomic_write(text_path, body)
        text_doc = json.loads(body)
        if text_doc.get("title") != work["title"] or text_doc.get("versionTitle") != work["version_title"]:
            raise ValueError(f"downloaded metadata does not match selection for {work['title']}")
        if text_doc.get("language") not in ("he", "Hebrew") or text_doc.get("isSource") is False:
            raise ValueError(f"selected file is not a Hebrew source text: {work['title']}")

        schema_meta: dict[str, Any] | None = None
        if work.get("schema_url"):
            if schema_path.exists():
                schema_body = schema_path.read_bytes()
            else:
                schema_response = fetch(str(work["schema_url"]), attempts=attempts, timeout=timeout)
                schema_body = schema_response.body
                json.loads(schema_body)
                atomic_write(schema_path, schema_body)
            schema_meta = {"path": str(schema_path.relative_to(snapshot_dir)), "sha256": sha256_bytes(schema_body)}

        boundary_meta: dict[str, Any] | None = None
        if work["corpus"] == "bavli":
            boundary_value = work.get("boundary_map")
            if not boundary_value:
                raise ValueError(f"boundary_map is required for Bavli work: {work['title']}")
            boundary_source_path = Path(str(boundary_value))
            if not boundary_source_path.is_absolute():
                boundary_source_path = manifest_path.parent / boundary_source_path
            boundary_doc = load_boundary_map(boundary_source_path, expected_work=str(work["title"]))
            boundary_body = (json.dumps(boundary_doc, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
            boundary_path = item_dir / "boundaries.json"
            if boundary_path.exists() and boundary_path.read_bytes() != boundary_body:
                raise FileExistsError(f"archived boundary map differs: {boundary_path}")
            atomic_write(boundary_path, boundary_body)
            boundary_source = boundary_doc.get("boundary_source") if isinstance(boundary_doc.get("boundary_source"), dict) else {}
            boundary_review = boundary_source.get("license_review") if isinstance(boundary_source.get("license_review"), dict) else {}
            boundary_license = str(boundary_source.get("license") or "unknown")
            boundary_review_status = boundary_review.get("status")
            boundary_meta = {
                "path": str(boundary_path.relative_to(snapshot_dir)),
                "sha256": sha256_bytes(boundary_body),
                "source_title": boundary_source.get("title"),
                "source_url": boundary_source.get("url"),
                "license": boundary_license,
                "license_review": boundary_review,
                "license_resolved": boundary_review_status == "approved" or (
                    boundary_license.strip().lower() not in UNKNOWN_LICENSES
                    and boundary_review_status != "rejected"
                ),
                "boundary_count": len(boundary_doc["boundaries"]),
            }

        license_name = str(text_doc.get("license") or "unknown")
        review = work.get("license_review") if isinstance(work.get("license_review"), dict) else {}
        review_status = review.get("status")
        reviewed = review_status == "approved"
        license_resolved = reviewed or (
            license_name.strip().lower() not in UNKNOWN_LICENSES and review_status != "rejected"
        )
        entry = {
            "provenance_id": pid,
            "corpus": work["corpus"],
            "title": work["title"],
            "he_title": text_doc.get("heTitle"),
            "version_title": work["version_title"],
            "version_source": text_doc.get("versionSource"),
            "license": license_name,
            "license_resolved": license_resolved,
            "license_review": review,
            "json_url": work["json_url"],
            "text": {
                "path": str(text_path.relative_to(snapshot_dir)),
                "sha256": sha256_bytes(body),
                "etag": text_response.etag if text_response else None,
                "last_modified": text_response.last_modified if text_response else None,
            },
            "schema": schema_meta,
            "boundary_map": boundary_meta,
            "downloaded_at": utc_now(),
        }
        write_json(item_dir / "metadata.json", entry)
        entries.append(entry)

    report = {
        "schema_version": 1,
        "snapshot": snapshot,
        "created_at": utc_now(),
        "manifest_path": str(manifest_path),
        "manifest_sha256": sha256_bytes(manifest_path.read_bytes()),
        "works": entries,
        "complete": len(entries) == len(works),
        "licenses_resolved": all(
            entry["license_resolved"] and (
                entry["corpus"] != "bavli"
                or bool(entry.get("boundary_map", {}).get("license_resolved"))
            )
            for entry in entries
        ),
    }
    write_json(report_path, report)
    return report

