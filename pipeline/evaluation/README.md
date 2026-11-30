# Hebrew retrieval development benchmark

`questions.json` is the editable source of truth. `review.md` is generated for human review. These 40 questions are separate from corpus QA: 20 per tractate, each with 14 Bavli, 3 Mishnah, and 3 Tosefta questions. All labels await user review.

The questions were adapted into Hebrew from Kollel Iyun Hadaf's public review questions by Rabbi Eliezer Chrysler. Each entry cites its page and question locator. Kiddushin's current pages include answers; the older Yevamot archive links separate answer pages. Tosefta entries are explicitly marked as questions derived from the published review topic and retargeted to a verified Tosefta parallel. They are not claimed to be original Tosefta questions from that publisher. Commentary-dependent parts were omitted. This first set uses one publisher and is a development benchmark, not a held-out test set or a representative survey of all study styles.

Source research also considered Yeshiva's tests and Har Etzion's lessons. The accessible, numbered review questions provided more reproducible locators for this version. Broken legacy Kiddushin `reviewq` links were replaced with the publisher's working `review/kd-rg-*` pages. No search snippets were used as final provenance.

## Review

For each `EVAL-*` entry, check that the Hebrew question is clear, the source citation is appropriate, and the quoted passages support the whole question. Set `review_status` to `approved` or `needs_revision` in JSON. Prior approval of QA-001 through QA-005 does not approve any evaluation label. Expected sources are curated positive labels, not an exhaustive catalog of every relevant passage; plausible unlabelled hits should be reviewed before making performance claims.

An evidence group contains alternative acceptable units. Different groups represent evidence required together. Supporting segments retain exact original text, including vocalization and editorial markers. References are checked against the pinned imported edition rather than inferred from printed Mishnah or Tosefta numbering. Unit IDs, segment references, and excerpts must all resolve.

Regenerate the review packet from `pipeline/`:

```bash
PYTHONPATH=src python3 - <<'PY'
from pathlib import Path
from mekorot_search.evaluation import load_dataset, review_markdown
path = Path('evaluation/questions.json')
dataset, _ = load_dataset(path)
path.with_name('review.md').write_text(review_markdown(dataset), encoding='utf-8')
PY
```

## Run

After importing the pinned corpus, run from `pipeline/`:

```bash
mekorot evaluate --dataset evaluation/questions.json --output evaluation/runs/local
```

For Docker (the image includes the evaluation dataset):

```bash
docker compose build api
docker compose run --rm -T --no-deps \
  -e MEKOROT_COMMIT="$(git rev-parse HEAD)" \
  -v "$PWD/evaluation/runs:/results" \
  api mekorot evaluate --dataset /app/evaluation/questions.json --output /results/local
```

Build from a clean implementation commit so the reported hash identifies the code being measured. Regenerate/rebuild after editing labels. The evaluator validates the package checksum and active database snapshot before querying, and rejects a snapshot switch during the run. No network calls or model calls occur during evaluation.

Every question is sent unchanged to `all_terms` search, with `limit=10` and no filters. The current search requires all query terms within one segment; natural questions are expected to expose this limitation. Do not strip question words or otherwise tune retrieval during this baseline measurement.

Metrics: Hit@K is 1 if any expected unit appears in the first K results; MRR@10 uses the rank of the first expected unit; evidence-group Recall@8 is the fraction of required groups covered in the first eight. A multi-group question has complete evidence only at recall 1. Metrics are macro-averaged overall and by tractate and primary corpus. Zero results score zero. A retrieval miss is recorded, not treated as a failed dataset validation or CI gate.

Reports include expected source ranks, returned units, snapshot, package and dataset checksums, implementation commit, and search parameters. Freeze reviewed labels before release comparisons; do not relabel questions based on what the current search happens to retrieve.

## First baseline: 2026-11-30

The [baseline report](runs/baseline-2026-11-30/report.md) and [raw results](runs/baseline-2026-11-30/results.json) record implementation `8b469b7a9c73f1bddd6601ef96dc4125581f1b28`. All 40 full questions returned zero results, so Hit@5/8/10, MRR@10, and evidence-group Recall@8 are all zero. Labels remain provisional.

A separate control confirmed that the active index contains 917 units and `אתרוג` returns five results. The failure is therefore consistent with the current all-terms, single-segment retrieval behavior, rather than an absent index. This benchmark deliberately retains natural questions and does not rewrite them into keyword queries. Improving question retrieval is a subsequent task; neither corpus boundaries nor search behavior was changed for this evaluation.
