# Mekorot corpus preparation

This package turns explicitly selected Hebrew editions from the Sefaria Export into deterministic JSONL files for the Mekorot RAG pipeline. The initial corpus is Kiddushin and Yevamot in Mishnah, Tosefta, and Bavli. Mishnah and Tosefta are exported as their numbered units; Bavli is divided into the 201 Kiddushin and 380 Yevamot top-level numbered sugyot in the Menachmiyot editions.

## Install

Python 3.10 or newer is sufficient. Runtime code uses only the standard library.

```bash
python -m pip install -e .
```

## Workflow

### 1. Discover available editions

```bash
corpus discover
```

This downloads Sefaria's current `books.json`, limits results to Hebrew base texts in the four supported corpora, excludes `merged` editions, and creates:

- `data/corpus/manifests/inventory.json`, containing edition candidates;
- `data/corpus/manifests/selection.json`, a review template;
- `data/corpus/manifests/books.json`, the archived catalog used for discovery.

The filter requires the base category depth used by the Sefaria export. This keeps descendant commentaries out of the inventory.

### 2. Review the selection manifest

For every work to include, copy one candidate's exact `version_title`, `json_url`, and `schema_url` into `selection.json`. Leave unselected entries null or remove them. Never select `merged`.

For each Bavli work, add `boundary_map`, relative to the selection manifest. The map records a reviewed ordered list of sugya starts. Each finalized start contains an exact-text anchor, a Sefaria `ref`, and its word offset within that segment. Ground-truth maps also declare `authority`, `scope`, and `expected_boundary_count`; preparation rejects draft, missing, ambiguous, duplicated, out-of-order, or count-mismatched boundaries.

License metadata lives inside each edition file and is recorded during download. If the edition says `unknown`, investigate its source and set `license_review.status` to `approved` only after that review. Set the status to `rejected` when published upstream terms conflict with otherwise permissive metadata; this explicitly blocks export until the edition is replaced or permission is documented. Put the decision and evidence in `license_review.note`.

See `examples/selection.sample.json` for the format.

### 3. Download an immutable snapshot

```bash
corpus download --manifest data/corpus/manifests/selection.json --snapshot 2026-09-14
```

Raw files, schemas, response metadata, URLs, and SHA-256 checksums are stored under `data/corpus/raw/<snapshot>/`. Re-running against the same manifest resumes missing files. Reusing a snapshot name with a different manifest is rejected.

### Extract a draft from the published Bavli editions

The Menachmiyot PDFs for Kiddushin and Yevamot contain numbered editorial divisions. With Poppler's `pdftotext` installed, create a draft map:

```bash
corpus extract-boundaries \
  --pdf bavli_qiddushin.pdf \
  --work Kiddushin \
  --source-title "מחברות מנחמיות — קידושין" \
  --source-url "https://assets.talmudyerushalmi.com/documents/research/bavli_qiddushin.pdf" \
  --output data/corpus/manifests/boundaries/kiddushin.json
```

The command intentionally writes `status: draft`. Align its anchors against the exact selected Sefaria edition:

```bash
corpus align-boundaries \
  --boundary-map data/corpus/manifests/boundaries/kiddushin-draft.json \
  --text data/corpus/raw/<snapshot>/items/<provenance-id>/text.json \
  --output data/corpus/private/boundaries/kiddushin-aligned.json \
  --report data/corpus/private/reports/kiddushin-alignment.json \
  --ground-truth
```

The report separates accepted matches from low-confidence, colliding, or out-of-order ones. `--ground-truth` preserves every Menachmiyot heading and returns ranked Sefaria candidates; it never collapses two editorial divisions.

Record one explicit source-position decision for every heading, then finalize the reviewed map:

```bash
corpus finalize-boundaries \
  --boundary-map data/corpus/private/boundaries/kiddushin-aligned.json \
  --text data/corpus/raw/<snapshot>/items/<provenance-id>/text.json \
  --decisions data/corpus/private/reviews/kiddushin-decisions.json \
  --output data/corpus/private/boundaries/kiddushin-reviewed.json \
  --report data/corpus/private/reports/kiddushin-review.json
```

Finalization requires exactly one decision per boundary, derives an exact Sefaria anchor, repairs PDF column order, and rejects missing, unknown, duplicate, or non-covering positions. It marks the output as Menachmiyot ground truth only after all divisions pass those checks.

When a printed mishnah immediately precedes a sugya, the draft attaches that contextual passage to the following sugya from the start of its Sefaria segment; the separately selected Mishnah corpus still supplies the canonical mishnah record. Menachmiyot controls where top-level units begin, while the selected Sefaria Wikisource edition supplies stored wording and canonical references. Lettered Menachmiyot sub-sugyot are deliberately not separate retrieval units.

### 4. Prepare and inspect

```bash
corpus prepare --snapshot 2026-09-14
```

Preparation walks the edition's address arrays according to its corpus, removes known presentation markup and footnotes, and preserves text, canonical references, parent references, ordering, and provenance. For Bavli it resolves every reviewed anchor uniquely, verifies full ordered coverage from the first passage through the end of the tractate, and assembles the spans into sugyot. Unknown markup or unresolved boundaries appear in `reports/<snapshot>/prepare.json` and block export. Empty source positions are reported without renumbering canonical references.

Before export, compare at least ten passages from each corpus against the selected online edition, including opening and closing passages, section transitions, and markup-heavy passages.

### 5. Validate and export

```bash
corpus validate --snapshot 2026-09-14
corpus export --snapshot 2026-09-14
```

Validation checks record shape, IDs, checksums, counts, provenance, preparation issues, and license resolution. Export copies only valid works to `data/corpus/ingestion/<snapshot>/` and writes `package.json`. If any selected work is excluded, the package is marked incomplete and the command exits with status 2.

The formal contracts are in `schemas/ingestion-record.schema.json` and `schemas/sugya-boundary-map.schema.json`.

## Data safety and reproducibility

- Reading text and search normalization are separate concerns; this tool never normalizes stored source text.
- Raw downloads are never silently replaced.
- Stable record IDs depend on corpus, title, edition, and source reference, while content changes are tracked by a separate checksum.
- Reports reconcile selected works, downloaded files, prepared records, exclusions, and final package contents.
- Acquisition requires internet access. Preparation, validation, and export run offline.

