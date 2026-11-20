from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from mekorot_corpus.cleaning import clean_text
from mekorot_corpus.discovery import discover, selection_template
from mekorot_corpus.downloader import download
from mekorot_corpus.exporter import export
from mekorot_corpus.preparer import prepare
from mekorot_corpus.util import load_jsonl
from mekorot_corpus.validator import validate


class CorpusPipelineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.root = self.base / "corpus"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write_json(self, name: str, value: object) -> Path:
        path = self.base / name
        path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        return path

    def test_discovery_keeps_only_base_hebrew_nonmerged_editions(self) -> None:
        catalog = {
            "books": [
                {"title": "Mishnah Berakhot", "language": "Hebrew", "versionTitle": "Edition A", "categories": ["Mishnah", "Seder Zeraim"], "json_url": "https://example.test/m.json"},
                {"title": "Mishnah Berakhot", "language": "Hebrew", "versionTitle": "merged", "categories": ["Mishnah", "Seder Zeraim"], "json_url": "https://example.test/merged.json"},
                {"title": "Commentary", "language": "Hebrew", "versionTitle": "Edition C", "categories": ["Mishnah", "Seder Zeraim", "Commentary"], "json_url": "https://example.test/c.json"},
                {"title": "Pirkei Avot", "language": "Hebrew", "versionTitle": "Edition P", "categories": ["Mishnah", "Seder Nezikin"], "json_url": "https://example.test/p.json"},
                {"title": "Tosefta Berakhot (Lieberman)", "language": "Hebrew", "versionTitle": "Edition L", "categories": ["Tosefta", "Lieberman Edition", "Seder Zeraim"], "json_url": "https://example.test/l.json"},
                {"title": "Ein Ayah", "language": "Hebrew", "versionTitle": "Edition E", "categories": ["Talmud", "Bavli", "Seder Zeraim"], "json_url": "https://example.test/ay.json"},
                {"title": "Berakhot", "language": "English", "versionTitle": "Translation", "categories": ["Talmud", "Bavli", "Seder Zeraim"], "json_url": "https://example.test/e.json"},
            ]
        }
        source = self.write_json("books.json", catalog)
        output = self.base / "inventory.json"
        inventory = discover(catalog=str(source), output=output)
        self.assertEqual(2, len(inventory["works"]))
        titles = {work["title"] for work in inventory["works"]}
        self.assertEqual({"Mishnah Berakhot", "Pirkei Avot"}, titles)
        berakhot = next(work for work in inventory["works"] if work["title"] == "Mishnah Berakhot")
        self.assertEqual("Edition A", berakhot["candidates"][0]["version_title"])
        template = selection_template(inventory, self.base / "selection.json")
        self.assertIsNone(template["works"][0]["version_title"])

    def test_end_to_end_offline_snapshot_for_all_four_corpora(self) -> None:
        documents = [
            ("mishnah", "Mishnah Berakhot", "משנה ברכות", ["Chapter", "Mishnah"], [["<small>א</small> מאימתי", "משנה שנייה"]]),
            ("tosefta", "Tosefta Berakhot", "תוספתא ברכות", ["Chapter", "Tosefta"], [["יחידה א", "יחידה ב"]]),
            ("bavli", "Berakhot", "ברכות", ["Daf", "Line"], [[], [], ["מתני׳ מאימתי", "וחכמים אומרים"], ["גמרא"]]),
            ("yerushalmi", "Jerusalem Talmud Berakhot", "תלמוד ירושלמי ברכות", ["Chapter", "Halakhah", "Segment"], [[["קטע א", "קטע ב<span> נוסף</span>"]]]),
        ]
        works = []
        for corpus, title, he_title, sections, text in documents:
            version = f"Explicit {corpus} edition"
            doc = {
                "language": "he", "isSource": True, "title": title, "heTitle": he_title,
                "versionTitle": version, "versionSource": "https://example.test/source",
                "license": "CC-BY", "sectionNames": sections, "text": text,
            }
            path = self.write_json(f"{corpus}.json", doc)
            schema = self.write_json(f"{corpus}-schema.json", {
                "title": title,
                "schema": {"depth": len(sections), "sectionNames": sections},
            })
            works.append({
                "corpus": corpus, "title": title, "version_title": version,
                "json_url": path.as_uri(), "schema_url": schema.as_uri(),
                "license_review": {"status": "pending", "note": "embedded license"},
            })
        manifest = self.write_json("selection.json", {"schema_version": 1, "works": works})

        downloaded = download(manifest_path=manifest, root=self.root, snapshot="fixture", attempts=1, timeout=5)
        self.assertTrue(downloaded["complete"])
        self.assertTrue(downloaded["licenses_resolved"])
        prepared = prepare(root=self.root, snapshot="fixture")
        self.assertTrue(prepared["complete"])
        checked = validate(root=self.root, snapshot="fixture")
        self.assertTrue(checked["valid"])
        package = export(root=self.root, snapshot="fixture")
        self.assertTrue(package["complete"])
        self.assertEqual(9, package["total_records"])

        files = list((self.root / "ingestion" / "fixture").glob("*.jsonl"))
        rows = [row for path in files for row in load_jsonl(path)]
        bavli = [row for row in rows if row["corpus"] == "bavli"]
        self.assertEqual(["Berakhot 2a:1", "Berakhot 2a:2", "Berakhot 2b:1"], [row["source_ref"] for row in bavli])
        self.assertEqual("Berakhot 2a", bavli[0]["parent_ref"])
        self.assertEqual("מאימתי", [row for row in rows if row["corpus"] == "mishnah"][0]["segments"][0]["text"].split()[-1])

    def test_cleaning_removes_known_footnotes_and_reports_unknown_tags(self) -> None:
        cleaned, unknown = clean_text('טקסט<sup class="footnote-marker">1</sup><i class="footnote">הערה</i><br>המשך')
        self.assertEqual("טקסט\nהמשך", cleaned)
        self.assertEqual([], unknown)
        cleaned, unknown = clean_text("<u>טקסט</u>")
        self.assertEqual("טקסט", cleaned)
        self.assertEqual(["u"], unknown)

    def test_unresolved_license_blocks_validation_and_export(self) -> None:
        doc = {
            "language": "he", "isSource": True, "title": "Mishnah Test", "heTitle": "משנה בדיקה",
            "versionTitle": "Unknown edition", "license": "unknown", "sectionNames": ["Chapter", "Mishnah"],
            "text": [["טקסט"]],
        }
        source = self.write_json("unknown.json", doc)
        schema = self.write_json("unknown-schema.json", {
            "title": "Mishnah Test", "schema": {"depth": 2, "sectionNames": ["Chapter", "Mishnah"]}
        })
        manifest = self.write_json("unknown-selection.json", {"works": [{
            "corpus": "mishnah", "title": "Mishnah Test", "version_title": "Unknown edition",
            "json_url": source.as_uri(), "schema_url": schema.as_uri(), "license_review": {"status": "pending"},
        }]})
        download(manifest_path=manifest, root=self.root, snapshot="unknown", attempts=1, timeout=5)
        prepare(root=self.root, snapshot="unknown")
        report = validate(root=self.root, snapshot="unknown")
        self.assertFalse(report["valid"])
        package = export(root=self.root, snapshot="unknown")
        self.assertFalse(package["complete"])
        self.assertEqual([], package["works"])
        self.assertEqual(1, len(package["excluded_works"]))


if __name__ == "__main__":
    unittest.main()
