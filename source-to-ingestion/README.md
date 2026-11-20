# Mekorot corpus preparation

This package turns explicitly selected Hebrew editions from the Sefaria Export into deterministic JSONL files for the Mekorot RAG pipeline. It covers Mishnah, Tosefta, Bavli, and Yerushalmi. Bavli and Yerushalmi are exported as referenced passages in v1; reviewed sugya grouping is deferred.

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

License metadata lives inside each edition file and is recorded during download. If the edition says `unknown`, investigate its source and set `license_review.status` to `approved` only after that review. Put the decision and evidence in `license_review.note`. An unresolved license blocks export.

See `examples/selection.sample.json` for the format.

### 3. Download an immutable snapshot

```bash
corpus download --manifest data/corpus/manifests/selection.json --snapshot 2026-09-14
```

Raw files, schemas, response metadata, URLs, and SHA-256 checksums are stored under `data/corpus/raw/<snapshot>/`. Re-running against the same manifest resumes missing files. Reusing a snapshot name with a different manifest is rejected.

### 4. Prepare and inspect

```bash
corpus prepare --snapshot 2026-09-14
```

Preparation walks the edition's address arrays according to its corpus, removes known presentation markup and footnotes, and preserves text, canonical references, parent references, ordering, and provenance. Unknown markup quarantines the affected passage and appears in `reports/<snapshot>/prepare.json`. Empty source positions are reported without renumbering canonical references.

Before export, compare at least ten passages from each corpus against the selected online edition, including opening and closing passages, section transitions, and markup-heavy passages.

### 5. Validate and export

```bash
corpus validate --snapshot 2026-09-14
corpus export --snapshot 2026-09-14
```

Validation checks record shape, IDs, checksums, counts, provenance, preparation issues, and license resolution. Export copies only valid works to `data/corpus/ingestion/<snapshot>/` and writes `package.json`. If any selected work is excluded, the package is marked incomplete and the command exits with status 2.

The formal record contract is in `schemas/ingestion-record.schema.json`.

## Data safety and reproducibility

- Reading text and search normalization are separate concerns; this tool never normalizes stored source text.
- Raw downloads are never silently replaced.
- Stable record IDs depend on corpus, title, edition, and source reference, while content changes are tracked by a separate checksum.
- Reports reconcile selected works, downloaded files, prepared records, exclusions, and final package contents.
- Acquisition requires internet access. Preparation, validation, and export run offline.

