# Separate retrieval benchmarks

These are different tasks and gold-label types. Scores are not pooled or directly interchangeable. The legacy benchmark remains unchanged.

## Legacy 72-question development benchmark

[Expanded historical report](../parent-child-local/report.md). Gold: assistant-authored expected source IDs and exact excerpts, awaiting user review.

| Model | Direct Hit@8 | Hierarchy Hit@8 | Combined Hit@8 |
|---|---:|---:|---:|
| e5-large | 0.611 | 0.667 | 0.653 |
| bge-m3 | 0.653 | 0.708 | 0.694 |
| qwen3-embedding-0.6B | 0.514 | 0.542 | 0.583 |

## Chidon v1 — publisher-location task

[Expanded passages and publisher references](chidon-v1/report.md). Status: complete.

| Model | Direct Location Hit@8 | Hierarchy Location Hit@8 | Combined Location Hit@8 |
|---|---:|---:|---:|
| e5-large | 0.810 | 0.734 | 0.800 |
| bge-m3 | 0.809 | 0.734 | 0.796 |
| qwen3-embedding-0.6B | 0.774 | 0.675 | 0.741 |

Lexical baseline: complete; {"location_hit@5": 0.002617801047120419, "location_hit@8": 0.002617801047120419, "location_hit@10": 0.002617801047120419, "location_mrr@10": 0.001963350785340314, "cited_location_coverage@8": 0.002617801047120419}.


## Zichru v1 — publisher-location task

[Expanded passages and publisher references](zichru-v1/report.md). Status: complete.

| Model | Direct Location Hit@8 | Hierarchy Location Hit@8 | Combined Location Hit@8 |
|---|---:|---:|---:|
| e5-large | 0.899 | 0.686 | 0.704 |
| bge-m3 | 0.899 | 0.642 | 0.660 |
| qwen3-embedding-0.6B | 0.918 | 0.686 | 0.761 |

Lexical baseline: complete; {"location_hit@5": 0.006289308176100629, "location_hit@8": 0.006289308176100629, "location_hit@10": 0.006289308176100629, "location_mrr@10": 0.006289308176100629, "cited_location_coverage@8": 0.006289308176100629}.


Location matches only establish that a returned matched child reaches a cited page/amud. They do not establish answer correctness. Exact-answer metrics are N/A for Chidon and Zichru.

## Execution verification

All 18 model/strategy runs and both lexical baselines completed. A prior [interrupted attempt](../publisher-local-2026-12-03-attempt-1/ATTEMPT.md) is preserved separately: concurrent integration tests temporarily activated a test snapshot, which the benchmark guard rejected. The complete run was restarted after testing finished, with the same fixed corpus and model builds.

[Artifact verification](verification.json) checks every per-question score, exact matched text against corpus offsets, build IDs, dataset hashes, aggregates, and expanded report coverage.
