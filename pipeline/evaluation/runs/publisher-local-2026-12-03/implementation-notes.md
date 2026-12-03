# Implementation and review notes

The approved plan was implemented on `main`, preserving the original 72-question dataset and historical reports. The source audit covers 785 Chidon items and 2,845 Zichru items. The retained benchmarks contain 764 and 159 questions respectively.

Two scope decisions are explicit:

- Zichru's 5786–5787 scope follows publisher filenames and adjacent weekly index headings, while retaining extracted headers and source PDFs. Some templates appear older; the scope may therefore include republished older quizzes.
- One otherwise eligible 515-character prompt is excluded to preserve the existing 500-character retrieval API limit. Its full text and exclusion reason remain in the audit; it was not truncated.

A fresh code review found two important issues before the full run: build IDs could change between strategies, and lexical failures could bypass failure reporting. Both were fixed with failing-then-passing regression tests. The comparison freezes one build map across both datasets and preserves operational failures separately from zero scores.

Further source inspection detached three PDF footer greetings from final answer-key cells and retained references to both supported tractates. Three cross-tractate prompts remain; counts by first cited tractate and inclusive membership counts are documented separately. Visual PDF checks are recorded with the benchmark source files.

An initial attempt was interrupted after concurrent integration tests temporarily activated a test snapshot. The guard rejected that change. The interrupted attempt, error, completed/partial records, and process log are preserved in the sibling attempt directory. The successful full comparison ran with no concurrent database tests.

Verification after the successful process exited:

- All 18 model/strategy runs and both lexical baselines completed.
- All 8,307 per-question model results were rescored from saved matched child spans.
- Every saved matched span was checked against its pinned corpus text and offsets.
- Dataset hashes, build IDs, question counts, metric aggregates, and 923 expanded question reports were verified.
- All 57 archived question/PDF source checksums matched their manifests.
- The legacy datasets and historical comparison files were unchanged.
- The full native regression suite passed 65 tests, with one existing Starlette deprecation warning.
- The original active corpus snapshot and all three active model builds remained intact after testing.

The exact-answer metrics are N/A for the new benchmarks. Publisher location overlap is not proof of answer completeness or correctness. The labels and extracted wording remain available for user review.
