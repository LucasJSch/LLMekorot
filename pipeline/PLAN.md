# Mekorot LLM — Local, Source-Grounded Hebrew Q&A

## Summary

Build a standalone application in `/home/iamai-sim/Documents/repos/lucas/mekorot_llm`.

The first release serves one user on localhost. Each Hebrew question independently retrieves passages from Mishnah, Tosefta, Bavli, and Yerushalmi, then produces a concise Hebrew answer with inspectable citations.

Answers describe the retrieved sources, preserve disagreements, and abstain when evidence is insufficient. They do not determine halacha or introduce independent reasoning.

## Architecture and User Experience

- **Application:** Python FastAPI backend serving a lightweight HTML/CSS/JavaScript interface. Use Hebrew labels, right-to-left layout, and accessible keyboard navigation.
- **Storage:** PostgreSQL for original texts, metadata, and lexical indexing. The first application milestone exposes search through FastAPI and a CLI; embeddings and answer generation follow after retrieval evaluation.
- **Inference:** Native Python/Transformers for BGE-M3, Qwen3-Embedding-0.6B, and multilingual-E5-large; Ollama on localhost for the separate description generator. No cloud fallback. The implemented parent–child milestone and comparison workflow are documented in [RETRIEVAL.md](RETRIEVAL.md).
- **Interface:** question field, submit button, loading/error states, concise answer, and source cards. Clicking a citation opens the original unit and highlights the supporting passage.
- **Operations:** CLI commands for corpus validation, indexing, model readiness checks, and starting the app. Process one answer request at a time to bound GPU memory usage.
- Separate ingestion, retrieval, and generation interfaces so later corpora or model providers can be added without rewriting the application.

## Corpus Contract

Provide UTF-8 JSONL files: **one complete meaningful unit per line**. You supply the unit boundaries, including sugyot.

Each record contains:

| Field | Meaning |
|---|---|
| `schema_version` | Initially `1` |
| `id` | Stable, globally unique unit identifier |
| `corpus` | `mishnah`, `tosefta`, `bavli`, or `yerushalmi` |
| `work` | Hebrew tractate/work name |
| `edition` | Identifier for the supplied textual edition |
| `unit_type` | `mishnah`, `tosefta_unit`, or `sugya` |
| `ref` | Human-readable Hebrew reference covering the unit |
| `order` | Integer ordering the unit within its work and edition |
| `title` | Optional supplied heading |
| `segments` | Ordered array of `{ref, text}` objects containing original text |

**Illustrative structure only; replace placeholder text with the actual source:**

```json
{"schema_version":1,"id":"bavli.berakhot.edition-a.sugya-0001","corpus":"bavli","work":"ברכות","edition":"edition-a","unit_type":"sugya","ref":"ברכות ב ע״א–ב ע״ב","order":1,"segments":[{"ref":"ברכות ב ע״א","text":"<הטקסט המקורי של החלק הראשון>"},{"ref":"ברכות ב ע״ב","text":"<המשך הטקסט המקורי>"}]}
```

- Segments identify reference boundaries within a unit; multiple segments may share a reference.
- Preserve supplied text exactly. Maintain a separate search representation with normalized Unicode, Hebrew marks, whitespace, and quotation punctuation.
- Validate required fields, duplicate identifiers, nonempty text, and ordering conflicts before indexing. Report file and line numbers for invalid records.
- Store complete units. Split unusually long units for retrieval at supplied segment or paragraph boundaries, retaining parent IDs, references, and exact character offsets. Use smaller subdivisions only when a single segment exceeds the configured model limit.
- Never infer or label new sugya boundaries automatically.
- Publish a JSON Schema, format guide, and clearly labeled synthetic fixtures. Later corpus types extend the same contract.
- Build indexes as versioned snapshots and activate only complete builds. Model or corpus changes invalidate incompatible embeddings.

## Retrieval, Answers, and Interfaces

### Retrieval

1. Normalize the question for search while preserving its original wording.
2. Retrieve the top 40 lexical and top 40 semantic matches.
3. Combine rankings using reciprocal rank fusion; deduplicate overlapping passages.
4. Select up to eight passages within the generation model’s configured context budget, preserving reference order within each source.
5. Expand to the complete parent unit when it fits; otherwise provide the selected passages with precise boundaries.

These are configurable starting defaults. No runtime web search, generated source expansion, or autonomous research loop is included.

### Source grounding

- Request structured output containing source-specific summaries, supporting passage IDs and exact excerpts, explicit disagreements when supported, and an evidence-sufficiency status.
- Require support for every substantive statement. Render citation labels from stored metadata; the model never supplies authoritative citation strings.
- Validate passage IDs against the actual context and verify quoted text against the original source.
- Run a separate local support-check pass over proposed statements and their evidence. Reject unsupported statements; if adequate support remains unavailable, return the retrieved passages with an insufficiency message.
- Do not display generation output before validation completes.
- Phrase abstention as “the retrieved passages do not provide enough information,” without claiming the entire corpus is silent.
- Treat missing models, timeouts, malformed output, and memory failures as operational errors, separately from insufficient evidence.

Automatic checks establish citation integrity but cannot guarantee interpretive accuracy; human-reviewed evaluation remains a release requirement.

### Public interfaces

- `POST /api/ask`: accepts `{question}`; returns status, supported answer items, server-resolved citations, and retrieved passages.
- `GET /api/units/{id}`: returns the complete original unit and reference metadata.
- `GET /api/status`: reports index and local-model readiness.

No accounts, persistent conversation history, follow-up context, or administrative web interface in v0.1.

## Validation and Defaults

- **Import tests:** all four corpus types, cross-reference sugyot, long-unit splitting, unchanged originals, invalid records, and reproducible reindexing.
- **Retrieval tests:** exact Hebrew phrases, unpointed queries against pointed text, paraphrases, Hebrew questions requiring Aramaic passages, and overlapping results.
- **Grounding tests:** fabricated IDs, altered quotations, valid citations attached to unsupported claims, insufficient evidence, conflicting sources, and requests for a final ruling.
- **Integration tests:** question → retrieval → validated answer → original source; empty index, unavailable models, context overflow, and interrupted indexing.
- **Browser checks:** RTL display, mixed reference notation, citation navigation, highlighting, and keyboard access.
- Assemble at least 30 human-reviewed questions covering all four corpora, disagreements, and unanswerable cases. Require zero invalid citations, zero unsupported claims in the reviewed release set, and an expected supporting unit in the top eight results for at least 90% of answerable cases.

**Defaults and prerequisites:** GPU capacity remains unknown, so model names and context limits are explicit configuration rather than hardcoded choices. Setup must verify available memory and Hebrew/Aramaic quality before accepting a model configuration. Models are provisioned ahead of offline operation; runtime makes no external requests. The supplied corpus and its reference accuracy remain prerequisites for full-corpus acceptance.
