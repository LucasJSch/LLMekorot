from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import quote

from .constants import CATALOG_URL, SCHEMA_BASE_URL
from .net import fetch
from .util import atomic_write, read_json, utc_now, write_json

BAVLI_TRACTATES = {
    "Arakhin", "Avodah Zarah", "Bava Batra", "Bava Kamma", "Bava Metzia", "Beitzah",
    "Bekhorot", "Berakhot", "Chagigah", "Chullin", "Eruvin", "Gittin", "Horayot",
    "Keritot", "Ketubot", "Kiddushin", "Makkot", "Megillah", "Meilah", "Menachot",
    "Moed Katan", "Nazir", "Nedarim", "Niddah", "Pesachim", "Rosh Hashanah",
    "Sanhedrin", "Shabbat", "Shevuot", "Sotah", "Sukkah", "Taanit", "Tamid",
    "Temurah", "Yevamot", "Yoma", "Zevachim",
}


def classify(entry: dict[str, Any]) -> str | None:
    categories = entry.get("categories")
    title = str(entry.get("title", ""))
    if not isinstance(categories, list):
        return None
    if len(categories) == 2 and categories[0] == "Mishnah" and (title.startswith("Mishnah ") or title == "Pirkei Avot"):
        return "mishnah"
    if len(categories) == 3 and categories[0] == "Tosefta" and title.startswith("Tosefta ") and not title.endswith(" (Lieberman)"):
        return "tosefta"
    if len(categories) == 3 and categories[:2] == ["Talmud", "Bavli"] and title in BAVLI_TRACTATES:
        return "bavli"
    if len(categories) == 3 and categories[:2] == ["Talmud", "Yerushalmi"] and title.startswith("Jerusalem Talmud "):
        return "yerushalmi"
    return None


def schema_url(title: str) -> str:
    # GCS schema object names use underscores between title words, unlike the
    # text export paths. Remaining punctuation still needs URL encoding.
    object_name = title.replace(" ", "_")
    return f"{SCHEMA_BASE_URL}/{quote(object_name, safe='_')}.json"


def discover(*, catalog: str, output: Path, catalog_cache: Path | None = None) -> dict[str, Any]:
    if catalog.startswith(("http://", "https://", "file://")):
        result = fetch(catalog)
        payload = result.body
        if catalog_cache:
            atomic_write(catalog_cache, payload)
        data = json.loads(payload)
    else:
        data = read_json(Path(catalog))
    books = data.get("books") if isinstance(data, dict) else None
    if not isinstance(books, list):
        raise ValueError("catalog must contain a 'books' array")

    works: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for entry in books:
        if not isinstance(entry, dict) or entry.get("language") not in ("Hebrew", "he"):
            continue
        corpus = classify(entry)
        if not corpus or entry.get("versionTitle") == "merged":
            continue
        url = entry.get("json_url")
        if not isinstance(url, str) or not url:
            continue
        candidate = {
            "version_title": entry.get("versionTitle"),
            "json_url": url,
            "schema_url": schema_url(str(entry["title"])),
            "categories": entry.get("categories"),
            "license": None,
            "license_status": "unresolved_until_download",
        }
        works[(corpus, str(entry["title"]))].append(candidate)

    inventory = {
        "schema_version": 1,
        "generated_at": utc_now(),
        "catalog_url": catalog,
        "works": [
            {"corpus": corpus, "title": title, "candidates": sorted(candidates, key=lambda c: str(c["version_title"]))}
            for (corpus, title), candidates in sorted(works.items())
        ],
    }
    write_json(output, inventory)
    return inventory


def selection_template(inventory: dict[str, Any], output: Path) -> dict[str, Any]:
    selection = {
        "schema_version": 1,
        "catalog_url": inventory.get("catalog_url", CATALOG_URL),
        "works": [
            {
                "corpus": work["corpus"],
                "title": work["title"],
                "version_title": None,
                "json_url": None,
                "schema_url": work["candidates"][0]["schema_url"] if work.get("candidates") else None,
                "license_review": {"status": "pending", "note": ""},
            }
            for work in inventory.get("works", [])
        ],
    }
    write_json(output, selection)
    return selection
