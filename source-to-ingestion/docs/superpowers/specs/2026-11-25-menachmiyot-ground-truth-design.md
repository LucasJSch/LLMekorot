# Menachmiyot Ground-Truth Alignment Design

## Intent

Use the top-level numbered sugya divisions in the Menachmiyot editions as the authoritative division of Bavli Kiddushin and Yevamot. Sefaria's selected Wikisource edition remains the clean base text and supplies canonical daf/segment references.

## Goals

- Preserve every top-level numbered Menachmiyot sugya exactly once and in printed reading order.
- Ignore lettered Menachmiyot sub-sugyot as independent retrieval units.
- Repair every low-confidence or colliding Sefaria alignment rather than discarding a Menachmiyot boundary.
- Produce strictly increasing, nonempty, fully covering sugya spans.
- Mark boundaries `reviewed` only after the Menachmiyot start has been reconciled with an exact Sefaria anchor.
- Regenerate and validate an immutable corpus snapshot.

## Non-goals

- Do not replace Sefaria with text extracted from the PDFs.
- Do not create embeddings, retrieval services, or an LLM answer layer.
- Do not promote lettered sub-sugya headings to corpus units.

## Constraints

- Menachmiyot controls division; Sefaria controls wording and canonical references.
- The expected top-level boundary counts are 200 for Kiddushin and 380 for Yevamot, based on the current PDF extraction.
- A boundary may not be silently collapsed because two draft anchors initially resolve to the same Sefaria position.
- Unresolved, duplicate, missing, non-monotonic, or empty boundaries block the reviewed export.
- Menachmiyot material is used for the owner's personal study corpus.

## Approaches considered

1. Fully automatic sequential alignment: fast, but unreliable where the editions differ or PDF extraction crosses columns.
2. Manual alignment of every boundary: reliable, but repeats work for hundreds of exact matches.
3. Hybrid alignment: retain exact matches, generate constrained candidates for exceptional boundaries, and manually reconcile only the exceptions.

The hybrid approach was selected because it preserves the authoritative editorial divisions without wasting the strong exact alignments already available.

## Result

The reviewed boundary maps contain all 200 Kiddushin and 380 Yevamot top-level divisions. Each start has an exact Sefaria anchor and reference. Preparation verifies one-to-one ordered coverage and records both Menachmiyot boundary provenance and Sefaria segment provenance in every Bavli record.
