# Parent–child retrieval implementation record

Approved design: parent–child retrieval with three local embedding models.

Use the pinned 917-unit corpus, shared passages constrained by all three tokenizers,
581 provisional source-linked sugya descriptions via local Ollama, and separate
Transformers adapters for BGE-M3, Qwen3-Embedding-0.6B, multilingual-e5-large.
Store exact source spans and versioned embeddings in PostgreSQL/pgvector. Keep the
old lexical interface. Add direct, hierarchy, and combined retrieval and a nine-run
evaluation matrix with provenance and operational measurements.

Implementation stages:
1. Deterministic passages and validated annotations.
2. Local model provisioning, adapters, worker, and generation.
3. Versioned database builds, retrieval, API and CLI.
4. Comparison reports, deployment, tests, and review.

Hardware preflight: nvidia-smi cannot communicate with the driver. Ollama is not
on PATH. Real GPU builds and comparisons remain conditional on these prerequisites.
Do not substitute mock scores for real measurements.

Work on main as explicitly requested; preserve untracked corpus QA work.

Progress:
- Source span/Unicode/annotation tests added before implementation.
- Additive migration applied after backup to `/tmp/mekorot-before-pgvector.dump`.
- Fixed existing Alembic driver selection to use the installed psycopg3 driver.
- Database activation/expansion/resume and lexical regression tests pass.
- Fresh review found checkpoint download, mutable revision directories, malformed
  generation, GPU contention, comparison errors, and measurement replay issues.
  Regression fixes are being verified.
- GPU works outside the sandbox: RTX 4060 Laptop, 8188 MiB, driver 580.178.04.
  PyTorch CUDA operation succeeded. Earlier failure was a sandbox restriction.

Ruling: Compute quote offsets deterministically rather than asking the generator
to count characters; repeated quotes use the first match in the supplied span.
Ruling: Busy GPU requests fail promptly instead of occupying worker threads;
this prevents generation/unload deadlock, but concurrent clients must retry.
Ruling: Preserve extracted passage topics while merging summaries; this protects
secondary topics at the cost of potentially longer topic lists.

Verification: 34 tests passed with PostgreSQL 18 / pgvector 0.8.2 and optional
inference dependencies, including the reviewer regression cases. One dependency
deprecation warning is emitted by Starlette's httpx TestClient integration.
Compose host-network override validates. Real-model provisioning/pilot and full
comparison are the remaining runtime verification, not simulated by unit tests.

Runtime verification: all three embedding models loaded offline on CUDA, returned
normalized 1024-dimensional vectors, and passed batch/single consistency checks.
Prepared 1462 shared passages covering every character of all 917 source units.
Native worker HTTP smoke passed. Docker suite: 32 passed, 2 optional inference
tests skipped. API lexical control still returns five results for אתרוג.

Ruling: Use the explicit Qwen3 4B instruction tag rather than `qwen3:4b`, which now
aliases the thinking variant; this matches the approved non-thinking generation
setting but requires a different pinned model download.
Ruling: Opening-marker-only units get neutral deterministic annotations; there
is insufficient source content for a meaningful generated topic.
Latest suite: 35 passed, including the heading-only regression. An unprivileged
sandbox run hung in the ASGI concurrency test and was interrupted; the full
outside-sandbox suite passed.

Pilot: the free-quotation version passed only 5/10 units; failures were altered
quotes. The source-ID version passed 10/10 source-reference checks. Spot checks
still found unreliable Hebrew paraphrases; descriptions remain provisional and
must not be presented as study answers. Failure/pilot artifacts are retained.

Ruling: The generator selects supplied source-span IDs; Python resolves exact
quotations and offsets. This removes quote-reproduction failures but does not
validate the model's interpretation of the selected evidence.
Ruling: Offer at most two concurrent description requests while holding the GPU
generation lock; the default remains one. Two slots are used for the full local
run to reduce processing time; peak generation memory must be observed.
Latest suite: 38 passed after bounded-submission/checkpoint regression fixes.

Deployment correction: PostgreSQL's original volume used glibc collation 2.41.
The initial Bookworm pgvector image provided 2.36. Switched to the official pinned
`0.8.7-pg18-trixie` image, updated the extension, verified 2.41 == 2.41, and reindexed
the database before any real embedding builds. Doctor now rejects a collation
mismatch. Latest full suite: 41 passed. Persistent `pipeline/.venv` is installed.

Completed runtime verification: all 581 descriptions passed source-reference
checks. All three 5,615-record CUDA builds activated successfully. Build times
were 64.2 s (BGE), 130.7 s (Qwen), and 63.4 s (E5); peak PyTorch allocation was
1.10, 1.39, and 1.09 GiB respectively (not total device/process memory).
All nine 72-question evaluations completed without operational failures.
BGE hierarchy had the highest development Hit@8 (70.8%); BGE combined scored
69.4% and remains the default. Unreviewed annotations and labels limit inference
from these results. No held-out or corpus-wide quality claim is made.

Final native suite: 41 passed. Rebuilt Docker package: 39 passed, two optional
inference tests skipped. Both emit one Starlette dependency deprecation warning.
Live HTTP checks passed for all models, including parent/passage/description
links and the unchanged five-hit אתרוג lexical control. Artifacts are in
`evaluation/runs/parent-child-local/`; complete JSON and Markdown descriptions
are in `retrieval-data/`. No deferred minor review issues; semantic annotation
review remains an explicitly documented next quality step. No push performed.
