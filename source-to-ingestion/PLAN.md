# Corpus Preparation Plan — Internet Sources to Ingestion Files

## Summary

Create a reproducible preparation pipeline in `mekorot_llm`:

**Discover editions → download → preserve originals → extract referenced text → validate → export JSONL.**

Preparation v1 covers Kiddushin and Yevamot in Mishnah, Tosefta, and Bavli. Bavli is divided using reviewed editorial sugya maps derived from the published Menachmiyot editions: 201 top-level Kiddushin sugyot and 380 top-level Yevamot sugyot. No OCR, translation, embeddings, or answer generation is included.

Use Sefaria’s structured exports as the primary acquisition source. Its export project provides a catalog, text files, and schemas through a public storage bucket. Verify representative files before bulk acquisition; raw payloads could not be inspected during this planning session. ([Export documentation](https://github.com/Sefaria/Sefaria-Export))

## 1. Discover and Download Explicit Editions

### Inventory and edition selection

- Enumerate base texts belonging to the four corpora. Exclude commentaries, modern explanations, translations, and unrelated category descendants.
- Produce an edition inventory containing work, corpus, exact version title, original-language status, source URL, reuse terms, available structure, and apparent coverage.
- Select one explicit edition per work. Prefer a complete base-text edition with documented reuse permission; prefer consistency across a corpus when coverage permits.
- Record selections in a version-controlled manifest. Flag ambiguous candidates for review rather than silently choosing or combining them.
- Do not use `merged.json`: merged exports may combine multiple editions. ([Merged-file behavior](https://github.com/Sefaria/Sefaria-Export))
- Record edition-specific attribution and licensing metadata. Missing license information is unresolved, not evidence of permission. ([Sefaria’s edition licensing guidance](https://developers.sefaria.org/docs/usage-of-our-name-and-logo))

### Acquisition

- First download one representative work from each corpus and its schema; validate the adapter against these samples.
- Then download only the selected editions and associated metadata.
- Preserve raw response bytes, download URL, retrieval timestamp, SHA-256 checksum, and upstream object version or ETag when available.
- Support resumable runs, bounded retries, and conservative concurrency. Never overwrite a completed snapshot with updated upstream content.
- Use the Sefaria text API only when a selected export is unavailable or metadata needs resolution. Request the exact edition and disable filling missing segments from other versions. Enumerate sections explicitly; a whole-work API reference does not necessarily return the whole work. ([Text API](https://developers.sefaria.org/reference/get-v3-texts))

**Deliverables:** edition manifest, immutable raw snapshot, attribution inventory, and download report.

## 2. Extract Text and Preserve References

Use each work’s schema to interpret its arrays and addresses. Do not assume all corpora—or all works—share the same structure.

| Corpus | Preparation v1 ingestion unit |
|---|---|
| Mishnah | Individual numbered mishnah |
| Tosefta | Individual numbered unit in the chosen edition |
| Bavli | Reviewed sugya assembled from exact referenced source spans |

Bavli records use `unit_type: "sugya"`. Menachmiyot is the ground-truth authority for top-level numbered divisions; lettered sub-sugyot remain inside their numbered parent. The selected Sefaria edition is authoritative for text and canonical references. The boundary source, checksum, authority, scope, exact aligned start/end positions, and review status are preserved separately from the base text.

Alignment is hybrid: extract the Menachmiyot body headings, retain all identities, generate ranked Sefaria candidates, explicitly review every start, and finalize only when the positions are unique, strictly increasing, and cover the complete tractate. Automatic confidence never deletes or merges a Menachmiyot division.

### Cleaning rules

- Preserve Hebrew and Aramaic, spelling, punctuation, vocalization, and source order.
- Parse HTML structurally. Remove presentation markup and identifiable editorial footnotes or commentary while preserving base text and meaningful paragraph breaks.
- Decode HTML entities. Do not remove text based solely on brackets, parentheses, Latin characters, or typography.
- Quarantine unfamiliar markup that could mix commentary with base text.
- Keep raw content alongside extracted text and record the transformation version.
- Put search normalization in a separate derived field or later indexing step; never replace the preserved reading text with normalized search text.
- Preserve empty positions in the reference mapping. Report missing text instead of renumbering later segments.
- Retain repeated passages at their distinct canonical locations.

**Deliverables:** canonical unit records, source-reference mapping, reviewed Bavli boundary maps, and extraction issue report.

## 3. Export the Ingestion Package

Keep the previously planned JSONL contract, extending it with reviewed sugya boundary provenance.

### Record contract

Retain:

`schema_version`, `id`, `corpus`, `work`, `edition`, `unit_type`, `ref`, `order`, `segments`.

Add:

- `source_ref`: machine-readable upstream reference.
- `parent_ref`: enclosing section for context expansion.
- `provenance_id`: link to the package’s edition and download manifest.

Allow `unit_type: "sugya"` alongside `mishnah` and `tosefta_unit`. Each sugya segment retains its own reference and original extracted text.

Generate stable IDs from corpus, work, edition, and canonical reference. Keep content checksums separate so correcting text does not change its identity.

### Package layout

```text
data/corpus/
  manifests/                 # Selected editions, provenance, attribution
  raw/<snapshot>/            # Original downloads and schemas
  prepared/<snapshot>/       # Referenced, extracted passages
  ingestion/<snapshot>/      # JSONL files and package manifest
  reports/<snapshot>/        # Coverage, validation, unresolved issues
```

- Export one JSONL file per work and edition.
- Include schema version, transformation version, checksums, record counts, and coverage status in the package manifest.
- Publish a sample package first, followed by the validated corpus package.
- Exclude failed works from export and mark the package incomplete; never silently describe a partial acquisition as the full corpus.

### Boundary-map maintenance

Keep the preserved base-text snapshot independent of its reviewed boundary map. Correcting a boundary regenerates sugya records without redownloading or manually copying source text, while every segment retains its original reference.

## 4. Commands and Acceptance Checks

Provide separate CLI steps:

```text
corpus discover
corpus download --manifest …
corpus prepare --snapshot …
corpus validate --snapshot …
corpus export --snapshot …
```

Each step reports its inputs, outputs, failures, and whether it can safely resume.

### Automated checks

- Every exported record resolves to an explicit edition and archived source.
- IDs are unique; references and ordering survive extraction.
- No merged editions, translations, or commentary enter the selected base-text corpus.
- Counts reconcile across raw structures, extracted passages, exclusions, and exported records.
- Empty sections, unusual address offsets, nested schemas, HTML notes, and repeated passages are handled correctly.
- Reprocessing the same snapshot produces identical ingestion content.
- The resulting JSONL passes the application’s ingestion schema and a dry-run import.

### Human review

Inspect at least ten passages per corpus, including opening and closing passages, section transitions, and markup-heavy examples. Compare both text and references against the selected edition.

**Completion criteria:** all manifest-selected works are accounted for; exported works have no unresolved reference or text-contamination errors; attribution is present; coverage limitations are explicit; and the package passes ingestion validation.

**Defaults:** internet access is needed for acquisition only. Preparation runs locally after download. Sugya annotation and model-based text rewriting are excluded from v1.
