# LLMekorot — Torah source retrieval

## 1. Project summary

LLMekorot is a local tool for finding Torah sources from Hebrew study questions.
The goal is to return inspectable original passages, preserve their references
and sugya context, and eventually produce concise Hebrew answers supported by
those passages.

The current application retrieves sources; answer generation is a later stage.
The initial corpus covers **Kiddushin and Yevamot** in:

- **Bavli:** 581 sugyot—201 in Kiddushin and 380 in Yevamot.
- **Mishnah:** individual mishnayot.
- **Tosefta:** individual numbered units/baraitot in the selected edition.

The corpus contains **917 source units**. Menachmiyot’s top-level numbered sugyot
are the authority for Bavli boundaries. Selected Sefaria editions supply the
stored text and canonical references. Their alignment decisions and source
provenance are preserved. Lettered Menachmiyot subdivisions remain inside their
numbered parent sugya.

### Corpus roadmap

Each version builds on the previous version’s corpus.

| Version | Corpus scope | Status |
|---|---|---|
| **v0** | Kiddushin and Yevamot: Bavli, Mishnah, and Tosefta | Current scope; retrieval implemented, review and quality improvements ongoing |
| **v1** | All tractates in Bavli, Mishnah, and Tosefta | Planned |
| **v2** | Add **Yerushalmi** | Planned |
| **v3** | Add **Mishneh Torah** (Rambam) | Planned |
| **v4** | Add **Mikra and mefarshei haMikra** (Tanakh and biblical commentaries) | Planned; commentary selection remains to be defined |

## 2. Planned architecture

The system separates corpus preparation, retrieval, and answer generation so
each can be validated and improved independently.

```mermaid
flowchart TD
    S[Sefaria selected editions] --> C[Referenced corpus units]
    M[Menachmiyot boundaries and alignment decisions] --> C
    C --> P[Exact child passages with source offsets]
    C --> O[Local Ollama: provisional sugya descriptions]
    P --> E[Python / Transformers embeddings]
    O --> E
    E --> DB[PostgreSQL + pgvector + lexical indexes]
    Q[Hebrew study question] --> API[FastAPI retrieval]
    DB --> API
    API --> R[Ranked passages, references, and parent context]
    R -. planned .-> A[Local answer generation and evidence checks]
    A -. planned .-> UI[Hebrew RTL study interface with citations]
```

| Component | Responsibility | Status |
|---|---|---|
| Python corpus pipeline | Download pinned editions, align boundaries, validate and export JSONL | Implemented for the initial corpus |
| PostgreSQL + pgvector | Preserve original units; store lexical indexes, vectors, annotations, and versioned builds | Implemented |
| Native Python / Transformers worker | Embed questions, source passages, and description cards using one local model at a time | Implemented |
| Local Ollama | Generate Hebrew sugya descriptions and topics linked to original spans | Implemented; annotations are provisional |
| FastAPI + CLI | Search, inspect exact passages, expand parent units, and report readiness | Implemented |
| Evaluation runner | Compare models and retrieval strategies on fixed questions and expected sources | Implemented |
| Answer generation | Produce supported Hebrew answer items, resolve citations, check evidence, and abstain when insufficient | Planned |
| Study interface | RTL question entry, results, source navigation, and citation highlighting | Planned |

### Parent–child retrieval

A **parent** is an original sugya, mishnah, or Tosefta unit. A **child** is a
smaller passage used for retrieval, with exact offsets back into that parent.
The current preparation produces 1,462 child passages, each fitting a shared
480-token limit under all three embedding tokenizers.

Sugya descriptions are separate searchable annotations. They contain summaries,
topics, and supporting source spans; they do not replace the original text.

Three retrieval strategies are available:

1. **Direct:** search all child passages with embeddings and keywords.
2. **Hierarchy:** search sugya descriptions, select 20 candidate sugyot, then
   search their child passages. This route covers Bavli sugyot.
3. **Combined:** merge direct and hierarchical passage rankings, then group hits
   by parent. This is the default and also reaches Mishnah and Tosefta.

Rankings are merged with reciprocal rank fusion. Results include exact matched
passages, neighboring segments, and links to the complete original parent.
The original lexical search endpoint remains available separately.

The three local embedding configurations are **BGE-M3**, **Qwen3-Embedding-0.6B**,
and **multilingual-E5-large**. Embeddings run through Transformers; the separate
description generator runs through Ollama. Model revisions, corpus snapshots,
and annotation versions identify each build. Only complete builds activate.

The planned answer stage will use retrieved evidence to explain sources and
their disagreements, with server-resolved citations and support checks. It will
report insufficient evidence when needed. It is not intended to issue halachic
rulings. No `/api/ask` implementation is available yet.

## 3. Current status and next steps

### Completed

- Prepared the initial corpus with Menachmiyot boundaries aligned to Sefaria text.
- Created a 35-sample corpus QA packet; the owner reviewed QA-001 through QA-005.
  This does not constitute approval of every corpus unit.
- Imported the corpus into PostgreSQL and exposed lexical search through FastAPI.
- Prepared 1,462 passages and generated 581 provisional sugya descriptions.
- Built and activated all three embedding indexes on an RTX 4060 Laptop GPU.
  Each build contains 5,615 source-passage and description records.
- Evaluated all nine model/strategy combinations against 72 Hebrew questions.
- Expanded the comparison report to show actual retrieved source text.
- Added 764 Chidon and 159 Zichru publisher-location questions, and completed
  18 model/strategy runs plus two lexical baselines with separate reports.

Original 72-question development results:

| Model | Direct Hit@8 | Hierarchy Hit@8 | Combined Hit@8 |
|---|---:|---:|---:|
| BGE-M3 | 65.3% | 70.8% | 69.4% |
| Qwen3-Embedding-0.6B | 51.4% | 54.2% | 58.3% |
| Multilingual-E5-large | 61.1% | 66.7% | 65.3% |

**Hit@8** is the percentage of questions for which at least one expected parent
source appears in the first eight results. It does not require finding every
necessary source or the precise answering excerpt. The reports also measure
excerpt coverage, evidence recall, rank, and latency.

BGE-M3 combined remains the default. Its measured warm median query latency was
about 230 ms. All 41 native tests passed in the completed implementation run;
the Docker package passed 39 tests with two optional inference tests skipped.

The 72 evaluation questions come from review pages for Kiddushin 2 and Yevamot
121. Their expected-source labels await review, and the set is too narrow for
corpus-wide quality claims. Description source-reference checks passed, but
spot checks found inaccurate interpretations. These annotations remain
**unreviewed** and should not be treated as study explanations.

Two additional [publisher-location benchmarks](pipeline/evaluation/benchmarks/README.md)
now cover 764 Chidon Part A questions and 159 Zichru quotation prompts across
Kiddushin and Yevamot. Original source files, extraction scripts, inclusion and
exclusion audits, and generated review files are committed. Their scores check
whether an actual returned child passage reaches a publisher-cited page or amud;
they do not establish answer correctness and are kept separate from the older
expected-source metrics. See the [separate benchmark comparisons](pipeline/evaluation/runs/publisher-local-2026-12-03/report.md).

### Next steps, in order

1. **Review evaluation labels and retrieved results.** Inspect the new publisher-location
   benchmarks and their extracted questions alongside original PDFs/HTML. For the
   older benchmark, check exact answering excerpts and plausible missing sources.
   Keep this separate from corpus boundary/text QA.
2. **Review and improve sugya descriptions.** Correct inaccurate summaries and
   topic labels, then rebuild versioned indexes and compare the effect.
3. **Analyze retrieval failures.** Determine whether each miss comes from
   wording, candidate selection, passage ranking, chunk boundaries, or labels.
   Change one factor at a time and retain direct/hierarchy/combined comparisons.
4. **Broaden evaluation.** Add reviewed questions across more dapim, Mishnah,
   Tosefta, multi-source questions, and questions without sufficient evidence.
   Reserve a separate test set before tuning further.
5. **Build the source-browsing interface.** Make it easy to inspect ranked hits,
   expand the full sugya, and see the exact supporting passage in RTL layout.
6. **Add grounded answer generation.** Implement structured answers, citation
   validation, evidence checks, and abstention; evaluate answer quality separately
   from retrieval quality.
7. **Expand the corpus according to the roadmap.** Complete tractate coverage
   in v1, add Yerushalmi in v2, Mishneh Torah in v3, then Mikra and its commentaries
   in v4. Verify
   edition structure, source provenance, and meaningful unit boundaries for each
   addition.

### Where to start

- [Corpus preparation and alignment](source-to-ingestion/README.md)
- [Retrieval setup, API usage, and benchmark commands](pipeline/RETRIEVAL.md)
- [Expanded comparison report](pipeline/evaluation/runs/parent-child-local/report.md)
- [Evaluation questions and review process](pipeline/evaluation/README.md)
- [Chidon and Zichru benchmark data, audits, and scoring](pipeline/evaluation/benchmarks/README.md)
- [Provisional sugya descriptions for review](pipeline/retrieval-data/descriptions.md)
- [Corpus QA review packet](source-to-ingestion/data/corpus/qa/personal-reviewed-v2-2026-11-27/review.md)
- [Longer-term application plan](pipeline/PLAN.md)

The longer-term plan contains original proposals; this README and the retrieval
guide describe the implemented milestone. Follow the retrieval guide for the
native GPU worker and Docker API setup. Local API documentation is available at
`http://127.0.0.1:8000/docs` while the API is running.

## 4. Discarded approaches and ideas to revisit

Some choices were replaced during implementation; others were postponed. They
should be reconsidered only against a concrete corpus or evaluation need.

| Approach | Current decision and reason | When it may help later |
|---|---|---|
| Menachmiyot PDF as the sole text source | Replaced by hybrid alignment: PDF boundaries plus structured Sefaria wording/references | Edition comparisons or material unavailable in structured form |
| Lettered sub-sugyot as separate parents | Excluded at the owner's request; preserve only top-level numbered sugyot | Optional navigation or additional child metadata without changing parent identities |
| Full-question lexical search alone | Retained as a baseline; it returned no results for the 72 full questions | Exact phrases and short keywords remain useful search modes |
| Strict hierarchy as the only route | Combined is the default because description omissions can exclude relevant sugyot | Reconsider after broader evaluation and better topic annotations |
| Generator-written supporting quotations | Replaced with selection of supplied span IDs; Python resolves exact quotations and offsets | Revisit only if exact-source validation remains reliable; source IDs already solve citation integrity |
| Generic `qwen3:4b` description model tag | Replaced with the explicit instruction-model tag after the generic tag resolved to a thinking variant | Compare other generators using pinned versions and reviewed description quality |
| Questions needing external sources or only partly supported by this corpus | Removed from the scored dataset at the owner's request | Restore as explicitly labelled tests when source coverage expands, or add separate abstention cases |
| AlHaTorah and other source providers | Outside the current ingestion path, which uses selected Sefaria editions | Additional editions, coverage gaps, and source comparison after evaluating structure and provenance |
| Answer generation and multi-turn study | Deferred while retrieval and source inspection are evaluated | Add generation after evidence quality is measured; consider conversation context later |
| Approximate vector indexes, reranking, and query rewriting | Potential improvements, not implemented; current corpus uses exact vector search | Benchmark when corpus size, latency, or failure analysis justifies the added complexity |

Any future change should preserve original source text, edition identity,
inspectable references, and reproducible evaluation artifacts.
