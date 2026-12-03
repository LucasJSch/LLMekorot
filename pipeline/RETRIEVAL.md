# Local parent–child retrieval

The lexical API is unchanged. Exact child passages belong to existing source
units; separate provisional Hebrew descriptions belong to Bavli sugyot. Mishnah
and Tosefta participate in direct search. Original text and boundaries stay intact.

## Verified local run

The full run generated 581 provisional sugya descriptions and prepared 1,462
source passages across 917 units. All three CUDA builds are active, each with
5,615 passage/description records. The live API and source-artifact links passed
checks for every model; the existing אתרוג lexical search still returns five hits.

All nine runs completed on the 72-question development set:

| Model | Direct Hit@8 | Hierarchy Hit@8 | Combined Hit@8 |
|---|---:|---:|---:|
| BGE-M3 | 65.3% | 70.8% | 69.4% |
| Qwen3 embedding 0.6B | 51.4% | 54.2% | 58.3% |
| Multilingual E5-large | 61.1% | 66.7% | 65.3% |

BGE-M3 combined remains the default. Its warm median latency was 230 ms and
p95 was 316 ms. The old full-question all-terms lexical baseline scored zero;
this comparison changes both dense retrieval and lexical matching, so the gain
cannot be attributed to embeddings alone. Labels cover only two source pages
and await review. Source-reference validation passed for all descriptions, but
spot checks found incorrect interpretations: these are retrieval experiments,
not trusted explanations.

See the [comparison report](evaluation/runs/parent-child-local/report.md),
[machine-readable results](evaluation/runs/parent-child-local/results.json), and
[description review packet](retrieval-data/descriptions.md). Build timings,
memory measurements, environment, and API smoke evidence accompany the report.

The [BGE-M3 failure review](evaluation/runs/parent-child-local/bge-m3/failures/report.md)
details all 22 combined Hit@8 misses, with proposed Hebrew answers, labelled
supporting excerpts, published-answer links, and the actual top-eight passages.
These answers and labels await human review; valid unlabelled alternatives may
exist. The report compares direct/hierarchy ranks without changing benchmark scores.

## Setup

Run from `pipeline/`, with Python 3.10+ and a working NVIDIA driver:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[inference]' pytest
export HF_HOME="$PWD/.local/huggingface"
export MEKOROT_MODEL_DIR="$PWD/.local/models"
```

Start a native Ollama server on `127.0.0.1:11434` using the official distribution.
`OLLAMA_URL` overrides that local address. No driver/system-service installation
is performed by these commands. Back up an existing database before changing its
image to the pgvector-enabled PostgreSQL 18 image:

```bash
mkdir -p .local
docker compose exec -T db pg_dump -U mekorot -Fc mekorot > .local/pre-vector.dump
docker compose up -d db
alembic upgrade head
mekorot import --package ../source-to-ingestion/data/corpus/ingestion/personal-reviewed-v2-2026-11-27/package.json
mekorot retrieval provision
mekorot retrieval doctor
```

The default generator is explicitly `qwen3:4b-instruct-2507-q4_K_M`; the generic
`qwen3:4b` tag currently resolves to a thinking variant. Provisioning downloads
the generator and three embedding checkpoints, recording
Ollama's digest and Hugging Face revisions. Checkpoints live in immutable revision
directories. Runtime inference is local/offline with no implicit model download.

Start the native embedding worker in a separate terminal:

```bash
mekorot retrieval worker
```

It listens on loopback port 8001, loads one model at a time, uses FP16 and batches
of four, and halves batches on CUDA out-of-memory. Failure at batch one is an
operational error. `--device cpu` explicitly selects diagnostic CPU operation.
Generation and embeddings share a file lock; busy embedding requests fail promptly
and can be retried. Generation unloads its model before releasing the lock.

## Prepare and build

```bash
mekorot retrieval prepare \
  --package ../source-to-ingestion/data/corpus/ingestion/personal-reviewed-v2-2026-11-27/package.json \
  --output retrieval-data/prepared.json
mekorot retrieval describe --prepared retrieval-data/prepared.json \
  --output retrieval-data/pilot.json --pilot
mekorot retrieval describe --prepared retrieval-data/prepared.json \
  --output retrieval-data/descriptions.json
```

The ten-sugya pilot includes short, long, and middle-length units. JSON and adjacent
Markdown expose topics and exact supporting spans. Full generation reuses cached
pilot annotations; failures are explicit. Annotations remain `unreviewed` and are
usable provisionally without approval. Edit JSON for review corrections; rebuilding
creates a new annotation version. Structural checks do not establish correctness
of interpretation. No evaluation questions or answer pages enter generation.

Every passage fits 480 tokens under all three tokenizers, including document
prefixes. Group consecutive segments within a parent; split oversized segments at
whitespace, then characters. Small whole-segment overlap is bounded to 96 tokens.
Offsets are half-open Unicode character positions in original source segments.
All source characters remain covered. Description cards obey the same token limit.

The generator extracts source-linked topics per passage and recursively merges
summaries in bounded groups of four. All extracted topics are retained. Python
resolves selected source-span IDs into original text and offsets; the model does
not write authoritative quotations. Invalid outputs receive
two repair attempts. Cache keys include source, prompt/schema version and digest.
Completed passage annotations are cached as well as complete sugyot. Units that
contain only opening markers receive neutral `source_heading` annotations without
invented subject matter.

Progress is checkpointed after every completed unit. For bounded parallel
generation, start Ollama with `OLLAMA_NUM_PARALLEL=2` and pass `--workers 2` to
`describe`; default is one. Embedding work remains excluded throughout generation.
The ten-sugya pilot passed source-reference validation after this change, but
spot checks found unreliable Hebrew interpretations. Treat descriptions as
experimental retrieval annotations, not study explanations or reviewed evidence.

```bash
for model in bge-m3 qwen3-embedding-0.6B e5-large; do
  mekorot retrieval embed --prepared retrieval-data/prepared.json \
    --annotations retrieval-data/descriptions.json --model "$model" --activate
done
```

Incomplete descriptions cannot activate a build. Repeating an interrupted build
resumes completed embeddings. Corpus, annotation, tokenizer/checkpoint changes
produce different build identities. Activation is atomic and preserves the prior
active build until completion. `mekorot retrieval activate BUILD_ID` can restore
an earlier complete build. Search uses exact cosine distance, without ANN indexes.

## API and search

Start the native API with `mekorot serve`, or use the Linux host-network override:

```bash
docker compose -f compose.yaml -f compose.retrieval.yaml up -d --build api
curl http://127.0.0.1:8000/api/retrieve \
  -H 'Content-Type: application/json' \
  -d '{"question":"באילו דרכים האשה נקנית?","model":"bge-m3","strategy":"combined","limit":10}'
mekorot retrieval search 'באילו דרכים האשה נקנית?' --model e5-large
```

The override requires Compose support for `!reset`; API port 8000 remains bound
to loopback, reaching the native worker and database on loopback. Optional request
filters: `corpus`, `work`, `unit_type`. Maximum result limit: 50 parents.

- `direct`: global dense passages plus OR-term lexical passages.
- `hierarchy`: dense/lexical descriptions select 20 sugyot, then search their
  children. Bavli-only; explicitly incompatible filters return 422.
- `combined` (default): merges both routes, preserving direct access to secondary
  topics omitted from descriptions.

Each child route retrieves 40 candidates. Reciprocal rank fusion uses constant
60 and equal route weights. Description-card rankings collapse by parent before
selection. Parent ranking uses its best fused child score with stable ID ties.
BGE-M3 is the configured initial default, not a claimed benchmark winner.

Results contain up to three exact matched children per parent, neighboring source
segments, provisional descriptions, route attribution, model/build provenance,
and full-parent URLs. Descriptions remain distinct from source evidence.

- `GET /api/passages/{id}?build_id=...`: source spans and neighbors.
- `GET /api/descriptions/{unit_id}?build_id=...`: versioned annotation.
- `GET /api/units/{id}?snapshot=...`: unchanged complete original unit.
- `GET /api/status`: lexical readiness, retrieval builds, and worker availability.

Missing/incompatible builds or unavailable inference return 503, without fallback.

## Compare and test

```bash
mekorot retrieval benchmark --dataset evaluation/questions.json \
  --output evaluation/runs/parent-child-local
pytest -q
```

The runner submits all 72 unchanged questions to nine model/strategy combinations
and the unchanged lexical baseline. All runs must share passages and descriptions;
snapshot/build switches invalidate a run. Existing reports are not overwritten.

JSON records exact hits/routes, provenance and per-question metrics. Markdown
compares model scores and differing top-eight source lists. Measures include
parent Hit@K/MRR, evidence-group recall, candidate-sugya recall, actual gold-excerpt
coverage and expanded-context coverage. Warm median/p95 latency excludes warmup;
model loading is recorded separately. Build manifests record throughput and peak
GPU memory. Operational failures receive no quality score and a nonzero CLI exit.

The 72 labels await user review and focus on two pages. Results are development
comparisons, not held-out corpus-wide quality claims. Core CI uses deterministic
inference fixtures and real PostgreSQL; optional inference dependencies enable
pooling/provisioning tests. Real GPU runs are recorded separately.
