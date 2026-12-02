# Mekorot search

See [RETRIEVAL.md](RETRIEVAL.md) for parent–child retrieval, local embedding models,
searchable sugya descriptions, and reproducible comparisons.

This API and CLI search the reviewed corpus in PostgreSQL. The index stores exact source text and a separate normalized search form. Search results link back to a full sugya, mishnah, or Tosefta unit. There is no answer generation in this release.

From `pipeline/`:

```bash
docker compose up -d --build
python3 -m venv .venv
.venv/bin/pip install -e .
DATABASE_URL=postgresql://mekorot:mekorot@localhost:5432/mekorot .venv/bin/alembic upgrade head
DATABASE_URL=postgresql://mekorot:mekorot@localhost:5432/mekorot .venv/bin/mekorot import --package ../source-to-ingestion/data/corpus/ingestion/personal-reviewed-v2-2026-11-27/package.json
DATABASE_URL=postgresql://mekorot:mekorot@localhost:5432/mekorot .venv/bin/mekorot search 'האשה נקנית'
```

The API is at http://localhost:8000/docs. Alternatively, run the CLI inside the container with `docker compose exec api mekorot import --package /corpus/personal-reviewed-v2-2026-11-27/package.json` after applying migrations there with `docker compose exec api alembic upgrade head` (the image includes the migration files).

Search modes are `all_terms` (default) and `phrase`. Filters include `corpus`, `work` (the Hebrew name in the record), and `unit_type`. A single Hebrew word in `all_terms` mode also matches inside longer words, so `אתרוג` finds `באתרוגייהו`; whole-word matches rank first. This is substring matching, not Hebrew stemming, and it can include unrelated words containing the same letters. A later RAG stage can add embeddings and answer generation.

The separate [Hebrew retrieval evaluation set](evaluation/README.md) contains 72 supported Hebrew questions from the selected Kiddushin 2 and Yevamot 121 review pages, expected passages, and a generated review packet. Questions with partial support or external-source dependencies have been removed. Run `mekorot evaluate --dataset evaluation/questions.json --output evaluation/runs/local` to measure the current search without rewriting queries. Labels await human review.
