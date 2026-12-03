# Hebrew retrieval evaluation: selected review pages

Additional independently versioned [Chidon and Zichru location benchmarks](benchmarks/README.md) preserve this original dataset and its reports. Their publisher-location scores are separate from the exact-evidence metrics below.

`questions.json` is the editable source of truth; `review.md` is the generated review packet. This replaces the original 40-question selection with supported questions from the two pages selected by the user.

| Source | Leaf subquestions on page | Removed | Retained |
|---|---:|---:|---:|
| [Kiddushin 2](https://www.dafyomi.co.il/kidushin/review/kd-rg-002.htm) | 34 | 5 | 29 |
| [Yevamot 121](https://www.shemayisrael.com/dafyomi2/yevamos/reviewq/ye-rq-121.htm) | 48 | 5 | 43 |
| Total | 82 | 10 | 72 |

Every source subquestion was considered. At the user's request, questions with partial support or external-source dependencies were removed. They are not queried or scored. The source manifest retains only their locators and removal reasons for audit. Validation requires every remaining locator exactly once.

Questions are independently worded in Hebrew with self-contained context. Numbered subdivisions such as 4(d)(1) and 4(d)(2) are separate entries; multiple sentences within a letter remain one question. IDs preserve source numbering, for example `EVAL-KID-002-4d1` and `EVAL-YEV-121-12d`. The previous three-corpus quotas and 40-question limit no longer apply. These are Bavli study questions; supporting passages can occur beyond the daf named in the source page.

The source publisher is Kollel Iyun Hadaf and the author is Rabbi Eliezer Chrysler. Every entry cites its question page, locator, and published answers. No source question is represented solely on the basis of a search snippet.

## Review

All 72 retained labels await user review, independently of corpus QA. Check wording, source locator, exact excerpts, and whether the evidence supports the whole question. Prior QA approval does not approve these evaluation labels.

The source pages and imported edition differ in two places: Yevamot 1(b) describes Rava's case as three days while the imported text says five; 6(b) names Yehudah ben Bava while the imported text names Yehudah ben Beteira. Their questions avoid embedding the disputed detail and their notes identify both readings. Corpus text and boundaries have not been changed.

Separate evidence groups represent sources required together; alternatives within a group are interchangeable. Segment references and excerpts are checked against the pinned snapshot `personal-reviewed-v2-2026-11-27`. Heading fragments from split references are not counted as required evidence. Positive labels are curated rather than exhaustive; inspect plausible unlabelled hits before declaring them irrelevant.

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

For Docker:

```bash
docker compose build api
mkdir -p evaluation/runs
docker compose run --rm -T --no-deps \
  --user "$(id -u):$(id -g)" \
  -e MEKOROT_COMMIT="$(git rev-parse HEAD)" \
  -v "$PWD/evaluation/runs:/results" \
  api mekorot evaluate --dataset /app/evaluation/questions.json --output /results/local
```

Build from a clean implementation commit so the hash identifies the measured code. Rebuild after changing the dataset. The runner validates package checksums and the active database snapshot and rejects a snapshot switch during a run. Evaluation makes no network or model calls.

All 72 questions are sent unchanged to `all_terms` search with `limit=10` and no filters. Hit@K measures any expected unit in the first K results. MRR@10 uses the first expected rank. Evidence-group Recall@8 measures the fraction of required groups covered in the first eight; complete evidence requires recall 1. Scores are macro-averaged overall and by source tractate and primary corpus. Low retrieval scores are findings, not CI failures.

The current search requires every query term within one segment. This benchmark deliberately retains full study questions rather than rewriting them into keywords. It is a development set drawn from two selected pages, not a representative or independent held-out test set. Freeze reviewed labels before release comparisons.

## History

The [current 72-question baseline](runs/baseline-v2-2026-11-30/report.md), with [raw results](runs/baseline-v2-2026-11-30/results.json), records implementation `d649997`. All 72 retained full questions returned zero results. The removed 10 questions were not submitted. Retrieval behavior was unchanged.

The original selection is preserved in `questions-v1.json` and `review-v1.md`. Its [40-question baseline](runs/baseline-2026-11-30/report.md) recorded zero results for all questions under implementation `8b469b7a9c73f1bddd6601ef96dc4125581f1b28`. That report is not the score for the current 72-question set.
