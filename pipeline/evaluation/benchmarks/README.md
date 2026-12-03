# Publisher-location benchmarks

These datasets supplement the original 72-question development benchmark; they do not replace its labels or historical runs. Scores stay separate because the tasks and label precision differ.

| Dataset | Task | Retained | Kiddushin | Yevamot | Audited publisher items |
|---|---|---:|---:|---:|---:|
| [Chidon v1](chidon-v1/review.md) | Numbered Part A study questions | 764 | 158 | 606 | 785 |
| [Zichru v1](zichru-v1/review.md) | Locate a supplied quotation associated with a verse | 159 | 83 | 76 | 2,845 |

Each directory contains `questions.json`, generated `review.md`, `manifest.json`, a complete item-level `audit.json`, and original downloaded files in `sources/`. References come from the publishers, not retrieval results or generated answers. The HTML reference marker / PDF answer key is stored separately and never appended to the query. Numbered multi-part questions stay intact. The source files are study materials, not indexed retrieval documents.

Chidon covers both complete Part A pages (164 Kiddushin and 621 Yevamot questions). Twenty-one items are excluded for commentary or context dependencies, missing references, or ambiguous/out-of-corpus references. No corrections to apparent publisher typos are inferred.

Zichru covers 55 publicly indexed quiz PDFs with 5786–5787 filenames, discovered on the publisher's [weekly files index](https://www.zichru.com/blog/chumash-simanim/mega-files-page) by 2026-12-03. All were accessible. This is a reproducible discovery scope, not a claim of complete archive coverage. The manifest records each adjacent weekly heading and extracted PDF header; visible headers sometimes reuse older templates, so scope uses the publisher's indexed filename year. The original PDFs are authoritative for visual inspection. Holiday quizzes appearing in the same series are included in the audit.

Zichru excludes out-of-corpus, commentary-dependent, and mixed out-of-corpus references. References to both Kiddushin and Yevamot are retained. The table counts each question once, by its first cited tractate; the manifest also records membership counts (86 Kiddushin and 76 Yevamot, including three cross-tractate prompts). A mixed citation is not assumed to provide an independently usable alternative. Twenty-nine duplicate eligible occurrences point to retained canonical questions. One otherwise eligible 515-character prompt is excluded because the unchanged retrieval API accepts at most 500 characters; it is not truncated. No exact normalized question overlap with the legacy benchmark was found. This does not rule out semantic overlap or model pretraining exposure.

PDF extraction inhibits inferred inter-letter spaces and collapses whitespace, preserving Hebrew marks and wording. Three trailing holiday greetings were detached from the final answer-key cell, with raw extraction and notes retained in the audit. Parenthesis order and some existing visual spacing can differ from the rendered PDF. The review files are provisional, and the user has not reviewed every label.

## Scoring

Schema v3 uses inclusive normalized Bavli amud intervals, with `2*daf` for amud a and `2*daf+1` for b. Original reference strings and daf/amud precision remain available. Daf-only labels accept both amudim. The pinned corpus must contain every labeled amud.

- **Location Hit@5/8/10:** at least one of the first K returned parents has an actual matched child segment on a cited location. The parent range and neighboring context do not count.
- **Location MRR@10:** reciprocal rank of the first such parent, or zero if absent.
- **Cited-location coverage@8:** fraction of distinct publisher locations reached by matched children in the first eight parents. This is not answer completeness.
- The lexical baseline applies the same rule to returned matched source segments.
- Exact answer and supporting-excerpt metrics are **N/A**, because publisher page labels do not establish exact supporting passages.

All queries use their extracted wording without filters, routing, rewriting, or answer-key text. Existing active embeddings, sugya descriptions, fusion settings, and parent/child limits remain fixed. Hierarchy searches Bavli sugyot; direct and combined retain the existing all-corpus scope. Scores must not be pooled with legacy exact-evidence metrics or between these two task types. An equivalent standalone Mishnah or Tosefta passage does not satisfy a publisher's Bavli page label; inspect such misses before treating them as failures to find useful sources. Every question has equal weight, so the larger Yevamot portion contributes more to Chidon's overall score; per-tractate scores are retained in the run JSON.

## Reproduce

From `pipeline/`, install the optional parsing dependencies and rebuild the datasets offline:

```sh
.venv/bin/pip install -e '.[benchmarks]'
.venv/bin/python scripts/build_publisher_benchmarks.py
```

With PostgreSQL, the existing active retrieval builds, and the native embedding worker running:

```sh
.venv/bin/mekorot retrieval benchmark \
  --dataset evaluation/benchmarks/chidon-v1/questions.json \
  --output evaluation/runs/chidon-v1-local-2026-12-03
.venv/bin/mekorot retrieval benchmark \
  --dataset evaluation/benchmarks/zichru-v1/questions.json \
  --output evaluation/runs/zichru-v1-local-2026-12-03
```

Use a fresh output directory for every invocation. Existing run directories are not overwritten. Models and strategies run sequentially; each strategy warms up once. Results include build IDs, checkpoint revisions and input hashes, dataset/package checksums, implementation commit, warm median/p95 latency, and operational errors. Compressed per-run `results.json.gz` retains exact matched passages and all per-question metrics. `report.md` links to expanded per-question files showing the combined strategy's top eight parents, including every returned matched child, alongside publisher references and model disagreements. `progress.json` records progress every 25 questions; incomplete runs are not complete scores.

`download-audit.json` records the initial downloads. `sources/index.html` preserves the discovery page. Original quiz files must be acquired explicitly if extending the scope; the offline builder does not guess URLs or silently fetch new material.

To freeze the same build map across both datasets and produce a separate-table overview, run:

```sh
.venv/bin/python scripts/run_publisher_benchmarks.py \
  --output evaluation/runs/publisher-local-2026-12-03
```

Run database integration tests before evaluation, or use a separate test database. The existing test fixtures temporarily activate test snapshots in their configured database; running them concurrently will invalidate the benchmark's fixed-snapshot guard.
