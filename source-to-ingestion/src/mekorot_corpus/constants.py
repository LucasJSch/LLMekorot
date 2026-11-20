from __future__ import annotations

from pathlib import Path

CATALOG_URL = "https://raw.githubusercontent.com/Sefaria/Sefaria-Export/master/books.json"
SCHEMA_BASE_URL = "https://storage.googleapis.com/sefaria-export/schemas"
TRANSFORMATION_VERSION = "1"
SCHEMA_VERSION = 1
CORPORA = ("mishnah", "tosefta", "bavli", "yerushalmi")


def corpus_root(value: str | Path) -> Path:
    return Path(value).expanduser().resolve()

