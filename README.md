# LLMekorot

LLMekorot is a local AI research tool that finds Torah sources from questions
asked in modern Hebrew. It returns the original Hebrew or Aramaic passage,
its precise reference, and the surrounding discussion so the reader can
check the source in context.

The first corpus covers **Kiddushin and Yevamot** in the Babylonian Talmud
(Bavli), Mishnah, and Tosefta. It contains 917 source units, including 581
Talmudic discussions (*sugyot*), divided into 1,462 searchable passages.

[Technical README and roadmap](tech_readme.md) · [Local setup and API](pipeline/RETRIEVAL.md) · [Benchmark results](pipeline/evaluation/runs/publisher-local-2026-12-03/report.md)

## How the system works

A modern Hebrew question can use very different words from the passage that
answers it. I designed a retrieval-augmented generation (RAG) workflow that
searches both the original text and model-generated descriptions of each
discussion. The main design challenge was preserving a verifiable link from
each search result back to the original source.

1. **Prepare the corpus.** Python scripts parse and normalize the sources,
   align Menachmiyot’s numbered sugya boundaries with Sefaria texts and
   references, and divide each source unit into smaller passages. Each passage
   retains its character offsets within the original unit.
2. **Generate searchable descriptions.** Qwen3-4B-Instruct produces structured
   Hebrew summaries, topics, and keywords. For each topic, the model selects
   supporting passages from a list of source IDs supplied in the prompt.
3. **Validate and retry.** Python resolves those IDs to exact quotations and
   checks them against the source. If validation fails, the model receives
   the error and can correct its output, with up to three attempts per passage.
   This verifies where the evidence came from. The accuracy of the model’s
   interpretation still requires human review.
4. **Retrieve and rank passages.** The API combines semantic vector search
   and PostgreSQL full-text search using reciprocal rank fusion (RRF). It
   groups matches by source unit and returns the matching text, neighboring
   segments, and a link to the full discussion.
5. **Evaluate retrieval.** An automated benchmark runner compares models and
   strategies on the same corpus snapshot. It records model revisions, index
   builds, retrieval scores, latency, and failures.

## Orchestration and technology

The agentic part of the workflow is limited to source selection and correction
during description generation. I used custom Python orchestration instead of
LangChain or LangGraph to control validation, retries, caching, checkpointing,
and GPU usage. This also makes it possible to resume interrupted work and
reproduce a comparison against fixed model and corpus versions.

| Component | Technology |
|---|---|
| Description generation | Qwen3-4B-Instruct-2507, quantized to Q4_K_M, served locally through Ollama |
| Embedding models | BGE-M3, Qwen3-Embedding-0.6B, multilingual-E5-large |
| Embedding inference | Hugging Face Transformers, PyTorch, CUDA |
| Orchestration | Python workflows with structured outputs, validation, retries, and checkpoints |
| Search and storage | PostgreSQL full-text search and pgvector |
| Backend and database tooling | FastAPI, Pydantic, psycopg, SQLAlchemy, Alembic |
| Infrastructure | Docker Compose and a native NVIDIA GPU inference worker |
| Testing and CI | pytest and GitHub Actions |

## Evaluation results

I ran three embedding models with three retrieval strategies on each of two
publisher benchmarks. That produced **18 runs across 923 questions**, plus
two lexical baselines, on an NVIDIA GeForce RTX 4060 Laptop GPU with 8 GB of VRAM.

- **Direct** searches all passages using embeddings and keywords.
- **Hierarchy** searches sugya descriptions first, then searches passages
  within the 20 highest-ranked candidate sugyot. This route covers Bavli only.
- **Combined** merges the direct and hierarchical rankings before grouping
  passages by source unit. This remains the API default.

**Location Hit@8** is the percentage of questions for which at least one of
the first eight returned source units contains a matched passage on a page
or page side cited by the publisher. A broad sugya that spans the cited page
counts only if a matched passage reaches that location.

| Benchmark | Embedding model | Direct | Hierarchy | Combined |
|---|---|---:|---:|---:|
| Chidon · 764 study questions | BGE-M3 | 80.9% | 73.4% | 79.6% |
| | Qwen3-Embedding-0.6B | 77.4% | 67.5% | 74.1% |
| | multilingual-E5-large | **81.0%** | 73.4% | 80.0% |
| Zichru · 159 quotation prompts | BGE-M3 | 89.9% | 64.2% | 66.0% |
| | Qwen3-Embedding-0.6B | **91.8%** | 68.6% | 76.1% |
| | multilingual-E5-large | 89.9% | 68.6% | 70.4% |

**Direct retrieval scored highest for every model on both benchmarks.**
On Chidon, E5-large led BGE-M3 by just one question. On Zichru, Qwen3
retrieved a cited location for 146 of 159 prompts. The results show why
I evaluate the added complexity of hierarchical search separately for each task.

The reports also measure Hit@5 and Hit@10, mean reciprocal rank (MRR@10),
cited-location coverage, and median and p95 query latency. A location match
alone cannot establish whether a passage fully answers a question. The
[original 72-question benchmark](pipeline/evaluation/runs/parent-child-local/report.md)
uses different labels and remains separate.

## Current scope and next steps

The implemented system enriches the corpus and retrieves sources. The next
steps are to review the generated descriptions, investigate retrieval misses,
and build an answer-generation stage that cites supporting passages and
reports insufficient evidence. Autonomous collaboration between multiple
agents remains a possible future extension.

See the [technical README](tech_readme.md) for the architecture diagram,
corpus roadmap, implementation status, and design decisions to revisit.
