# Menachmiyot Hybrid Alignment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Preserve and review every top-level Menachmiyot sugya boundary while aligning it to the selected Sefaria text without silent collapse.

**Architecture:** Menachmiyot remains the boundary authority and Sefaria remains the text/reference authority. The aligner preserves input identity and order, emits ranked Sefaria candidates for exceptional starts, and blocks final preparation until a one-to-one reviewed map is strictly ordered and complete.

**Tech Stack:** Python 3.10+ standard library, JSON/JSONL, `pdftotext`, `unittest`, Sefaria Export JSON.

**Spec:** `docs/superpowers/specs/2026-11-25-menachmiyot-ground-truth-design.md`

## Global Constraints

- Preserve exactly 200 Kiddushin and 380 Yevamot top-level numbered Menachmiyot boundaries.
- Ignore lettered sub-sugya headings as independent units.
- Never discard or merge a boundary because draft anchors collide.
- Sefaria wording and canonical references are stored; Menachmiyot controls division.
- Only individually reconciled exact anchors receive `status: reviewed`.
- Any unresolved, duplicate, non-monotonic, empty, or missing boundary blocks reviewed export.

## Review Focus

- PDF columns yield headings out of extraction order: retain Menachmiyot identity and repair printed order without renumbering away a boundary.
- Two different headings initially select the same Sefaria words: return separate ranked candidates and block rather than collapse.
- A Menachmiyot anchor differs materially from Sefaria wording: bound candidate search by daf and neighboring confirmed starts.
- The opening Mishnah crosses a daf boundary: force the first sugya to the tractate's first nonempty Sefaria passage.
- The final heading or tractate colophon resembles an anchor: ensure the last genuine boundary extends through the final source passage.

---

### Task 1: Preserve ground-truth boundaries and produce review candidates

**Files:**
- Modify: `src/mekorot_corpus/boundaries.py`
- Modify: `src/mekorot_corpus/cli.py`
- Test: `tests/test_pipeline.py`

**Interfaces:**
- Consumes: extracted boundary-map JSON and selected Sefaria edition JSON.
- Produces: `align_boundary_map(...) -> dict[str, Any]` with every input boundary retained; each report result includes ranked `candidates` containing `ref`, `text`, `score`, `leaf_index`, and `word_index`.

- [ ] **Step 1: Write failing tests for identity, order, collisions, and ranked candidates**

Add tests asserting that two headings matching one initial position both remain in the output, keep their original IDs, are not marked reviewed, and receive distinct ranked alternatives. Add a test that a lettered heading remains excluded by `extract_menachmiyot`.

- [ ] **Step 2: Run the focused tests and confirm the current collapse behavior fails them**

Run: `PYTHONPATH=src python3 -m unittest tests.test_pipeline.CorpusPipelineTests.test_ground_truth_alignment_never_collapses_boundaries -v`

Expected: FAIL because `--provisional-order` currently removes a colliding boundary.

- [ ] **Step 3: Implement ranked candidate generation without collapse**

In `boundaries.py`, replace the collapse/sort branch with candidate reporting that preserves the boundary list and original IDs. Constrain candidates to the parsed daf when present and to the interval between neighboring confirmed boundaries when available. Never change a collision to `reviewed` automatically.

- [ ] **Step 4: Replace the misleading CLI option**

In `cli.py`, replace `--provisional-order` with `--ground-truth` and document that it preserves every division, emits review candidates, and exits status 2 while exceptions remain.

- [ ] **Step 5: Run the boundary and full test suites**

Run: `PYTHONPATH=src python3 -m unittest discover -s tests -v`

Expected: all tests PASS.

- [ ] **Step 6: Commit the aligner behavior**

```bash
git add src/mekorot_corpus/boundaries.py src/mekorot_corpus/cli.py tests/test_pipeline.py
git commit -m "fix: preserve Menachmiyot ground-truth boundaries"
```

### Task 2: Reconcile every exceptional boundary

**Files:**
- Generate (private, ignored): `data/corpus/private/boundaries/kiddushin.json`
- Generate (private, ignored): `data/corpus/private/boundaries/yevamot.json`
- Generate (private, ignored): `data/corpus/private/reports/kiddushin-ground-truth-alignment.json`
- Generate (private, ignored): `data/corpus/private/reports/yevamot-ground-truth-alignment.json`

**Interfaces:**
- Consumes: Task 1 ranked candidate reports, Menachmiyot PDFs, and archived Sefaria JSON.
- Produces: reviewed maps with exact unique anchors: 200 Kiddushin boundaries and 380 Yevamot boundaries.

- [ ] **Step 1: Regenerate ground-truth reports from the untouched extracted drafts**

Run `corpus align-boundaries --ground-truth` for each tractate against the selected Wikisource JSON. Confirm reports retain totals of 200 and 380.

- [ ] **Step 2: Reconcile the 38 low-confidence starts**

For each result below the review threshold, compare its Menachmiyot heading and printed opening with ranked Sefaria candidates inside the cited daf range. Select an exact Sefaria anchor and retain the original Menachmiyot boundary identity.

- [ ] **Step 3: Reconcile the 9 collisions**

Use the preceding and following confirmed boundaries to identify a distinct start for both headings. If PDF extraction combined columns or chose the wrong opening line, correct the draft anchor; do not remove either heading.

- [ ] **Step 4: Verify tractate edges and change reconciled statuses to reviewed**

Assert that the first boundary begins at `(0, 0)`, starts are unique and strictly increasing, the last sugya reaches the final Sefaria passage, and all statuses are `reviewed`.

- [ ] **Step 5: Record the reconciliation summary**

Reports must state input count, reviewed count, unresolved count, collision count, and every manual override with original anchor, selected anchor, Sefaria ref, and reason.

### Task 3: Enforce reviewed ground-truth completeness

**Files:**
- Modify: `src/mekorot_corpus/preparer.py`
- Modify: `src/mekorot_corpus/validator.py`
- Modify: `schemas/sugya-boundary-map.schema.json`
- Modify: `schemas/ingestion-record.schema.json`
- Test: `tests/test_pipeline.py`

**Interfaces:**
- Consumes: reviewed boundary maps from Task 2.
- Produces: preparation and validation reports that reject missing, provisional, duplicate, unordered, or empty ground-truth units.

- [ ] **Step 1: Write failing completeness tests**

Add fixtures proving a ground-truth map fails when a boundary is provisional, when expected counts differ, when two starts resolve to one position, and when the final span is empty. Assert that a complete reviewed fixture passes and records `boundary.status == "reviewed"`.

- [ ] **Step 2: Run the focused tests and confirm failures**

Run: `PYTHONPATH=src python3 -m unittest tests.test_pipeline.CorpusPipelineTests.test_ground_truth_map_requires_all_reviewed_boundaries -v`

Expected: FAIL because preparation currently accepts `provisional` boundaries.

- [ ] **Step 3: Add explicit ground-truth metadata and checks**

Extend the map schema with `boundary_source.authority` equal to `ground_truth` and `boundary_source.scope` equal to `top_level_numbered_sugyot`. For such maps, preparation accepts only `reviewed`, enforces the tractate's declared `expected_boundary_count`, and retains the authority/scope in each ingestion record's boundary provenance.

- [ ] **Step 4: Run schema, focused, and full tests**

Run: `for f in schemas/*.json examples/*.json; do python3 -m json.tool "$f" >/dev/null || exit 1; done`

Run: `PYTHONPATH=src python3 -m unittest discover -s tests -v`

Expected: JSON checks succeed and all tests PASS.

- [ ] **Step 5: Commit completeness enforcement**

```bash
git add src/mekorot_corpus/preparer.py src/mekorot_corpus/validator.py schemas tests/test_pipeline.py
git commit -m "feat: enforce reviewed Menachmiyot coverage"
```

### Task 4: Regenerate, validate, document, and hand off the reviewed corpus

**Files:**
- Modify: `README.md`
- Modify: `PLAN.md`
- Generate (private, ignored): `data/corpus/{raw,prepared,reports,ingestion}/<reviewed-snapshot>/`

**Interfaces:**
- Consumes: completed code and reviewed maps from Tasks 1–3.
- Produces: an immutable reviewed corpus package and reproducibility documentation.

- [ ] **Step 1: Update documentation**

Document Menachmiyot as ground truth for top-level divisions, Sefaria as base text/reference authority, the hybrid review workflow, and the prohibition on silent collapse.

- [ ] **Step 2: Create a fresh immutable snapshot**

Run download, prepare, validate, and export with a new reviewed snapshot name. Do not reuse or mutate the existing provisional snapshots.

- [ ] **Step 3: Verify corpus counts and statuses**

Assert 200 Kiddushin and 380 Yevamot Bavli records, 47 and 128 Mishnah records, 58 and 103 Tosefta records, for 916 total records. Assert every Bavli record has `boundary.status == "reviewed"` and validation reports no errors.

- [ ] **Step 4: Run final verification**

Run: `PYTHONPATH=src python3 -m unittest discover -s tests -v`

Run: `python3 -m compileall -q src`

Run: `git diff --check`

Expected: all tests pass, compilation succeeds, and no diff errors are reported.

- [ ] **Step 5: Commit documentation**

```bash
git add README.md PLAN.md docs/superpowers
git commit -m "docs: define Menachmiyot hybrid alignment workflow"
```
