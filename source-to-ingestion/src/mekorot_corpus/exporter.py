from __future__ import annotations

import shutil
from pathlib import Path

from .constants import SCHEMA_VERSION, TRANSFORMATION_VERSION
from .util import read_json, sha256_file, utc_now, write_json
from .validator import validate


def export(*, root: Path, snapshot: str) -> dict:
    validation = validate(root=root, snapshot=snapshot)
    destination = root / "ingestion" / snapshot
    if destination.exists() and any(destination.iterdir()):
        raise FileExistsError(f"ingestion snapshot already exists: {destination}")
    destination.mkdir(parents=True, exist_ok=True)
    exported = []
    excluded = []
    for work in validation["works"]:
        if not work["valid"]:
            excluded.append({"provenance_id": work["provenance_id"], "errors": work["errors"]})
            continue
        source = root / "prepared" / snapshot / work["output"]
        target = destination / work["output"]
        shutil.copyfile(source, target)
        exported.append({
            "provenance_id": work["provenance_id"],
            "corpus": work["corpus"],
            "title": work["title"],
            "edition": work["version_title"],
            "file": target.name,
            "sha256": sha256_file(target),
            "record_count": work["record_count"],
        })
    package = {
        "schema_version": SCHEMA_VERSION,
        "transformation_version": TRANSFORMATION_VERSION,
        "snapshot": snapshot,
        "created_at": utc_now(),
        "complete": validation["valid"] and len(exported) == len(validation["works"]),
        "works": exported,
        "excluded_works": excluded,
        "total_records": sum(item["record_count"] for item in exported),
    }
    write_json(destination / "package.json", package)
    return package

