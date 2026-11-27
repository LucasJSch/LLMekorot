from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from mekorot_corpus.cleaning import clean_text
from mekorot_corpus.boundaries import (
    align_boundary_map,
    extract_menachmiyot,
    finalize_boundary_map,
    normalize_search,
    normalized_with_offsets,
)
from mekorot_corpus.cli import build_parser
from mekorot_corpus.discovery import discover, selection_template
from mekorot_corpus.downloader import download
from mekorot_corpus.exporter import export
from mekorot_corpus.preparer import _prepare_sugyot, _resolve_start, prepare
from mekorot_corpus.util import load_jsonl, sha256_bytes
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
            selected = {
                "corpus": corpus, "title": title, "version_title": version,
                "json_url": path.as_uri(), "schema_url": schema.as_uri(),
                "license_review": {"status": "pending", "note": "embedded license"},
            }
            if corpus == "bavli":
                boundary_path = self.write_json("berakhot-boundaries.json", {
                    "schema_version": 1,
                    "work": "Berakhot",
                    "unit_type": "sugya",
                    "hierarchy_level": "top_level",
                    "boundary_source": {
                        "title": "Reviewed fixture division",
                        "url": "https://example.test/boundaries",
                        "license": "CC-BY",
                        "license_review": {"status": "pending", "note": "embedded license"},
                    },
                    "boundaries": [
                        {"id": "sugya-1", "title": "מאימתי", "status": "reviewed", "start": {"ref": "Berakhot 2a:1", "text": "מתני׳ מאימתי"}},
                        {"id": "sugya-2", "title": "וחכמים", "status": "reviewed", "start": {"ref": "Berakhot 2a:2", "text": "וחכמים אומרים"}},
                    ],
                })
                selected["boundary_map"] = boundary_path.name
            works.append(selected)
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
        self.assertEqual(8, package["total_records"])

        files = list((self.root / "ingestion" / "fixture").glob("*.jsonl"))
        rows = [row for path in files for row in load_jsonl(path)]
        bavli = [row for row in rows if row["corpus"] == "bavli"]
        self.assertEqual(["Berakhot sugya-1", "Berakhot sugya-2"], [row["source_ref"] for row in bavli])
        self.assertEqual(["ברכות 2a:1"], [segment["ref"] for segment in bavli[0]["segments"]])
        self.assertEqual(["ברכות 2a:2", "ברכות 2b:1"], [segment["ref"] for segment in bavli[1]["segments"]])
        self.assertEqual("Reviewed fixture division", bavli[0]["boundary"]["source_title"])
        self.assertEqual("מאימתי", [row for row in rows if row["corpus"] == "mishnah"][0]["segments"][0]["text"].split()[-1])

    def test_search_normalization_preserves_original_offsets(self) -> None:
        text = "מַתְנִי׳  האשה—נקנית"
        normalized, offsets = normalized_with_offsets(text)
        self.assertEqual("מתני האשה נקנית", normalized)
        start = normalized.index("האשה")
        self.assertEqual("האשה", text[offsets[start]:offsets[start] + 4])
        self.assertEqual("האשה נקנית", normalize_search("הָאִשָּׁה, נקנית!"))

    def test_ground_truth_alignment_never_collapses_boundaries(self) -> None:
        text = self.write_json("yevamot.json", {
            "title": "Yevamot", "sectionNames": ["Daf", "Line"],
            "text": [[], [], ["מתני׳ חמש עשרה נשים פוטרות צרותיהן"],
                     ["ואשת אחיו שלא היה בעולמו וכלתו", "סוגיה אחרת מתחילה כאן",
                      "סוגיה אחרת ממש מתחילה כאן"]],
        })
        draft = self.write_json("yevamot-draft.json", {
            "schema_version": 1, "work": "Yevamot", "unit_type": "sugya",
            "hierarchy_level": "top_level",
            "boundary_source": {
                "title": "Fixture", "url": "https://example.test", "license": "private-study",
                "license_review": {"status": "pending", "note": ""},
            },
            "boundaries": [
                {"id": "draft-1", "title": "Opening (2b)", "status": "draft",
                 "start": {"text": "ואשת אחיו שלא היה בעולמו", "include_segment_start": True}},
                {"id": "draft-2", "title": "Next", "status": "draft",
                 "start": {"text": "סוגיה אחרת מתחילה כאן"}},
                {"id": "draft-3", "title": "Duplicate", "status": "draft",
                 "start": {"text": "סוגיה אחרת מתחילה כאן"}},
            ],
        })
        output, report = self.base / "aligned.json", self.base / "alignment-report.json"
        summary = align_boundary_map(
            boundary_path=draft, text_path=text, output=output, report_path=report,
            minimum_score=0.68, minimum_margin=0.02, ground_truth=True,
        )
        aligned = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(3, summary["output_boundaries"])
        self.assertEqual(["draft-1", "draft-2", "draft-3"], [item["id"] for item in aligned["boundaries"]])
        self.assertEqual("Yevamot 2a:1", aligned["boundaries"][0]["start"]["ref"])
        self.assertEqual("collision", summary["results"][1]["status"])
        self.assertEqual("collision", summary["results"][2]["status"])
        for result in summary["results"][1:]:
            self.assertGreaterEqual(len(result["candidates"]), 2)
            self.assertNotEqual(result["candidates"][0]["ref"], result["candidates"][1]["ref"])
            self.assertEqual(
                {"ref", "text", "score", "leaf_index", "word_index"},
                set(result["candidates"][0]),
            )
        self.assertEqual(["draft", "draft"], [item["status"] for item in aligned["boundaries"][1:]])

    def test_menachmiyot_extraction_excludes_lettered_sub_sugyot(self) -> None:
        pdf = self.base / "fixture.pdf"
        pdf.write_bytes(b"fixture")
        output = self.base / "boundaries.json"
        extracted = "\n".join([
            "פתח דבר 1",
            "סוגיה 5: סוגיה ראשית",
            "כותרת תוכן עניינים 12",
            "סוגיה 6: סוגיה שניה",
            "כותרת תוכן עניינים שניה 14",
            "[משנה א]",
            "פתיחת המשנה עצמה 1",
            "סוגיה 5: סוגיה ראשית",
            "פתיחת סוגיה ראשית 12",
            "סוגיה 5א: תת סוגיה",
            "פתיחת תת סוגיה 13",
            "סוגיה 6: סוגיה שניה",
            "פתיחת סוגיה שניה 14",
            "סוגיה [ :7סוגיה שלישית ]",
            "פתיחת סוגיה שלישית 15",
        ])

        def fake_pdftotext(args: list[str], **_: object) -> None:
            Path(args[3]).write_text(extracted, encoding="utf-8")

        with patch("mekorot_corpus.boundaries.subprocess.run", side_effect=fake_pdftotext):
            result = extract_menachmiyot(
                pdf=pdf, output=output, work="Yevamot", source_title="Fixture",
                source_url="https://example.test/fixture.pdf", license_name="private-study",
            )

        self.assertEqual(3, len(result["boundaries"]))
        self.assertEqual(
            ["סוגיה 5: סוגיה ראשית", "סוגיה 6: סוגיה שניה", "סוגיה [ :7סוגיה שלישית ]"],
            [boundary["label"] for boundary in result["boundaries"]],
        )
        self.assertEqual(
            ["פתיחת המשנה עצמה", "פתיחת סוגיה שניה", "פתיחת סוגיה שלישית"],
            [boundary["start"]["text"] for boundary in result["boundaries"]],
        )

    def test_align_cli_exposes_ground_truth_mode(self) -> None:
        args = build_parser().parse_args([
            "align-boundaries", "--boundary-map", "draft.json", "--text", "text.json",
            "--output", "aligned.json", "--report", "report.json", "--ground-truth",
        ])
        self.assertTrue(args.ground_truth)

    def test_ground_truth_alignment_marks_reversed_starts_for_review(self) -> None:
        text = self.write_json("reversed-text.json", {
            "title": "Yevamot", "sectionNames": ["Daf", "Line"],
            "text": [[], [], ["פתיחת סוגיה ראשונה ממש", "פתיחת סוגיה שניה ממש"]],
        })
        draft = self.write_json("reversed-draft.json", {
            "schema_version": 1, "work": "Yevamot", "unit_type": "sugya",
            "hierarchy_level": "top_level",
            "boundary_source": {
                "title": "Fixture", "url": "https://example.test", "license": "private-study",
                "license_review": {"status": "pending", "note": ""},
            },
            "boundaries": [
                {"id": "later", "title": "Later (ב ע\"א)", "status": "draft", "start": {"text": "פתיחת סוגיה שניה ממש"}},
                {"id": "earlier", "title": "Earlier (ב ע\"א)", "status": "draft", "start": {"text": "פתיחת סוגיה ראשונה ממש"}},
            ],
        })
        output, report = self.base / "reversed-aligned.json", self.base / "reversed-report.json"
        summary = align_boundary_map(
            boundary_path=draft, text_path=text, output=output, report_path=report,
            minimum_score=0.68, minimum_margin=0.02, ground_truth=True,
        )
        aligned = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(["later", "earlier"], [item["id"] for item in aligned["boundaries"]])
        self.assertEqual(["draft", "draft"], [item["status"] for item in aligned["boundaries"]])
        self.assertEqual(["out_of_order", "out_of_order"], [item["status"] for item in summary["results"]])

    def test_alignment_searches_both_sides_of_a_daf_range(self) -> None:
        text = self.write_json("daf-range-text.json", {
            "title": "Kiddushin", "sectionNames": ["Daf", "Line"],
            "text": [*([[]] * 96), ["טקסט שאינו מתאים לפתיחת הסוגיה"], ["עשרה קבים חכמה ירדו לעולם"]],
        })
        draft = self.write_json("daf-range-draft.json", {
            "schema_version": 1, "work": "Kiddushin", "unit_type": "sugya",
            "hierarchy_level": "top_level",
            "boundary_source": {
                "title": "Fixture", "url": "https://example.test", "license": "private-study",
                "license_review": {"status": "pending", "note": ""},
            },
            "boundaries": [{
                "id": "range", "title": "חכמה (מט ע\"א - ע\"ב)", "status": "draft",
                "start": {"text": "עשרה קבים חכמה ירדו לעולם"},
            }],
        })
        output, report = self.base / "daf-range-aligned.json", self.base / "daf-range-report.json"
        summary = align_boundary_map(
            boundary_path=draft, text_path=text, output=output, report_path=report,
            minimum_score=0.68, minimum_margin=0.02, ground_truth=True,
        )
        aligned = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual("Kiddushin 49b:1", aligned["boundaries"][0]["start"]["ref"])
        self.assertEqual(["49a", "49b"], summary["results"][0]["daf_hints"])

    def test_finalize_requires_and_audits_one_decision_per_boundary(self) -> None:
        text = self.write_json("review-text.json", {
            "title": "Kiddushin", "sectionNames": ["Daf", "Line"],
            "text": [[], [], ["פתיחת המסכת ממש", "המשך ראשון"], ["פתיחת סוגיה שניה", "סיום"]],
        })
        aligned = self.write_json("review-aligned.json", {
            "schema_version": 1, "work": "Kiddushin", "unit_type": "sugya",
            "hierarchy_level": "top_level",
            "boundary_source": {
                "title": "Fixture", "url": "https://example.test", "license": "private-study",
                "license_review": {"status": "pending", "note": ""},
            },
            # Deliberately in PDF extraction order, rather than source order.
            "boundaries": [
                {"id": "second", "title": "Second", "status": "draft",
                 "start": {"ref": "Kiddushin 2b:1", "text": "פתיחת סוגיה שניה"}},
                {"id": "first", "title": "First", "status": "provisional",
                 "start": {"ref": "Kiddushin 2a:1", "text": "פתיחת המסכת ממש"}},
            ],
        })
        decisions = self.write_json("review-decisions.json", {
            "schema_version": 1, "work": "Kiddushin", "decisions": [
                {"boundary_id": "second", "ref": "Kiddushin 2b:1", "word_index": 0,
                 "reason": "Menachmiyot heading confirmed against the selected text"},
                {"boundary_id": "first", "ref": "Kiddushin 2a:1", "word_index": 0,
                 "reason": "Opening division begins with the tractate"},
            ],
        })
        output, report = self.base / "reviewed.json", self.base / "review-report.json"
        summary = finalize_boundary_map(
            boundary_path=aligned, text_path=text, decisions_path=decisions,
            output=output, report_path=report,
        )
        reviewed = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(["first", "second"], [item["id"] for item in reviewed["boundaries"]])
        self.assertEqual(["reviewed", "reviewed"], [item["status"] for item in reviewed["boundaries"]])
        self.assertEqual("פתיחת המסכת ממש", reviewed["boundaries"][0]["start"]["text"])
        self.assertEqual(0, reviewed["boundaries"][0]["start"]["word_index"])
        self.assertEqual("ground_truth", reviewed["boundary_source"]["authority"])
        self.assertEqual("top_level_numbered_sugyot", reviewed["boundary_source"]["scope"])
        self.assertEqual(2, reviewed["boundary_source"]["expected_boundary_count"])
        self.assertEqual(2, summary["reviewed"])
        self.assertEqual(0, summary["unresolved"])
        self.assertEqual(2, len(summary["decisions"]))

        incomplete = self.write_json("incomplete-decisions.json", {
            "schema_version": 1, "work": "Kiddushin", "decisions": [
                {"boundary_id": "first", "ref": "Kiddushin 2a:1", "word_index": 0,
                 "reason": "Opening division"},
            ],
        })
        with self.assertRaisesRegex(ValueError, "missing review decisions.*second"):
            finalize_boundary_map(
                boundary_path=aligned, text_path=text, decisions_path=incomplete,
                output=output, report_path=report,
            )

    def test_reviewed_word_index_resolves_short_and_repeated_anchors(self) -> None:
        leaves = [{
            "source_ref": "Yevamot 40a:12", "ref": "יבמות 40a:12",
            "text": "אם יש שם אב נכסים של אב ואחר כך אם יש שם אב נכסים של אב",
        }]
        repeated = {
            "id": "repeated", "status": "reviewed",
            "start": {
                "ref": "Yevamot 40a:12", "text": "אם יש שם אב נכסים של אב",
                "word_index": 9,
            },
        }
        self.assertEqual((0, 32), _resolve_start(repeated, leaves))

        short_leaves = [{"source_ref": "Yevamot 50b:13", "ref": "יבמות 50b:13", "text": "אמר רבא"}]
        short = {
            "id": "short", "status": "reviewed",
            "start": {"ref": "Yevamot 50b:13", "text": "אמר רבא", "word_index": 0},
        }
        self.assertEqual((0, 0), _resolve_start(short, short_leaves))

    def test_unreviewed_bavli_boundary_blocks_preparation(self) -> None:
        doc = {
            "language": "he", "isSource": True, "title": "Kiddushin", "heTitle": "קידושין",
            "versionTitle": "Fixture", "license": "CC-BY", "sectionNames": ["Daf", "Line"],
            "text": [[], [], ["מתני׳ האשה נקנית", "גמרא"]],
        }
        source = self.write_json("kiddushin.json", doc)
        schema = self.write_json("kiddushin-schema.json", {
            "title": "Kiddushin", "schema": {"depth": 2, "sectionNames": ["Daf", "Line"]},
        })
        boundary = self.write_json("kiddushin-boundaries.json", {
            "schema_version": 1, "work": "Kiddushin", "unit_type": "sugya", "hierarchy_level": "top_level",
            "boundary_source": {
                "title": "Fixture", "url": "https://example.test", "license": "CC-BY",
                "license_review": {"status": "pending", "note": "embedded license"},
            },
            "boundaries": [{"id": "s1", "title": "Opening", "status": "draft", "start": {"text": "מתני׳ האשה נקנית"}}],
        })
        manifest = self.write_json("kiddushin-selection.json", {"schema_version": 1, "works": [{
            "corpus": "bavli", "title": "Kiddushin", "version_title": "Fixture",
            "json_url": source.as_uri(), "schema_url": schema.as_uri(), "boundary_map": boundary.name,
        }]})
        download(manifest_path=manifest, root=self.root, snapshot="draft", attempts=1, timeout=5)
        report = prepare(root=self.root, snapshot="draft")
        self.assertFalse(report["complete"])
        self.assertIn("unreviewed_boundary", {issue["code"] for issue in report["works"][0]["issues"]})

    def test_ground_truth_map_requires_all_reviewed_boundaries(self) -> None:
        raw_dir = self.base / "raw"
        raw_dir.mkdir()
        path = self.write_json("ground-truth.json", {
            "schema_version": 1, "work": "Kiddushin", "unit_type": "sugya",
            "hierarchy_level": "top_level",
            "boundary_source": {
                "title": "Menachmiyot", "url": "https://example.test/menachmiyot",
                "license": "private-study", "license_review": {"status": "approved", "note": "personal use"},
                "authority": "ground_truth", "scope": "top_level_numbered_sugyot",
                "expected_boundary_count": 2,
            },
            "boundaries": [
                {"id": "s1", "title": "First", "status": "reviewed",
                 "start": {"ref": "Kiddushin 2a:1", "text": "פתיחת מסכת ארוכה"}},
                {"id": "s2", "title": "Second", "status": "provisional",
                 "start": {"ref": "Kiddushin 2a:2", "text": "פתיחת סוגיה שניה"}},
            ],
        })
        archived = raw_dir / path.name
        archived.write_bytes(path.read_bytes())
        entry = {
            "title": "Kiddushin", "version_title": "Fixture", "provenance_id": "fixture",
            "boundary_map": {"path": archived.name, "sha256": sha256_bytes(archived.read_bytes())},
        }
        doc = {"title": "Kiddushin", "heTitle": "קידושין"}
        leaves = [
            {"source_ref": "Kiddushin 2a:1", "ref": "קידושין 2a:1", "text": "פתיחת מסכת ארוכה"},
            {"source_ref": "Kiddushin 2a:2", "ref": "קידושין 2a:2", "text": "פתיחת סוגיה שניה וסופה"},
        ]
        rows, issues = _prepare_sugyot(entry, doc, leaves, raw_dir)
        self.assertEqual([], rows)
        self.assertIn("unreviewed_ground_truth_boundary", {issue["code"] for issue in issues})

        value = json.loads(archived.read_text(encoding="utf-8"))
        value["boundaries"][1]["status"] = "reviewed"
        value["boundary_source"]["expected_boundary_count"] = 3
        archived.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        entry["boundary_map"]["sha256"] = sha256_bytes(archived.read_bytes())
        rows, issues = _prepare_sugyot(entry, doc, leaves, raw_dir)
        self.assertEqual([], rows)
        self.assertIn("boundary_count", {issue["code"] for issue in issues})

        value["boundary_source"]["expected_boundary_count"] = 2
        archived.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        entry["boundary_map"]["sha256"] = sha256_bytes(archived.read_bytes())
        rows, issues = _prepare_sugyot(entry, doc, leaves, raw_dir)
        self.assertEqual([], issues)
        self.assertEqual(2, len(rows))
        self.assertEqual("reviewed", rows[0]["boundary"]["status"])
        self.assertEqual("ground_truth", rows[0]["boundary"]["authority"])
        self.assertEqual("top_level_numbered_sugyot", rows[0]["boundary"]["scope"])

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

    def test_rejected_review_overrides_embedded_public_domain_label(self) -> None:
        doc = {
            "language": "he", "isSource": True, "title": "Tosefta Test", "heTitle": "תוספתא בדיקה",
            "versionTitle": "Conflicting edition", "license": "Public Domain",
            "sectionNames": ["Chapter", "Tosefta"], "text": [["ברייתא"]],
        }
        source = self.write_json("conflict.json", doc)
        schema = self.write_json("conflict-schema.json", {
            "title": "Tosefta Test", "schema": {"depth": 2, "sectionNames": ["Chapter", "Tosefta"]},
        })
        manifest = self.write_json("conflict-selection.json", {"works": [{
            "corpus": "tosefta", "title": "Tosefta Test", "version_title": "Conflicting edition",
            "json_url": source.as_uri(), "schema_url": schema.as_uri(),
            "license_review": {"status": "rejected", "note": "upstream terms conflict"},
        }]})
        report = download(manifest_path=manifest, root=self.root, snapshot="conflict", attempts=1, timeout=5)
        self.assertFalse(report["licenses_resolved"])
        prepare(root=self.root, snapshot="conflict")
        self.assertFalse(validate(root=self.root, snapshot="conflict")["valid"])


if __name__ == "__main__":
    unittest.main()
