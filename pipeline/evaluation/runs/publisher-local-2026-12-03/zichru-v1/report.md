# Zichru — three-model location benchmark

Questions: 159. Task: quotation_location. Status: complete.

Hit@K ranks parents, but only an actual matched child overlapping a cited location counts. Neighboring context and the parent range do not count. MRR@10 uses the first matching parent. Coverage@8 is the fraction of distinct cited locations reached, not answer completeness. Daf-only references accept both amudim.

**Exact answer / supporting excerpt metrics: N/A.** Publisher locations have not been individually reviewed by the user.

Dataset SHA-256: `030f16bbce3f6ac57b3349d44666d38f392965899ac33759d993e91d2c2b8d8f`. Implementation: `4c0ea56c2052071c463fc6c0b93271fc2595a79a`.

Location precision: {"daf": 162}.

| Model | Strategy | Status | Location Hit@5 | Location Hit@8 | Location Hit@10 | Location MRR@10 | Coverage@8 | Median / p95 seconds |
|---|---|---|---:|---:|---:|---:|---:|---:|
| bge-m3 | direct | complete | 0.887 | 0.899 | 0.906 | 0.779 | 0.899 | 0.260 / 0.693 |
| bge-m3 | hierarchy | complete | 0.616 | 0.642 | 0.648 | 0.495 | 0.635 | 0.275 / 0.648 |
| bge-m3 | combined | complete | 0.648 | 0.660 | 0.673 | 0.569 | 0.654 | 0.629 / 1.991 |
| qwen3-embedding-0.6B | direct | complete | 0.906 | 0.918 | 0.925 | 0.660 | 0.918 | 0.233 / 0.413 |
| qwen3-embedding-0.6B | hierarchy | complete | 0.673 | 0.686 | 0.711 | 0.556 | 0.686 | 0.277 / 0.636 |
| qwen3-embedding-0.6B | combined | complete | 0.730 | 0.761 | 0.774 | 0.600 | 0.755 | 0.409 / 0.837 |
| e5-large | direct | complete | 0.887 | 0.899 | 0.906 | 0.769 | 0.899 | 0.212 / 0.384 |
| e5-large | hierarchy | complete | 0.642 | 0.686 | 0.698 | 0.536 | 0.676 | 0.226 / 0.496 |
| e5-large | combined | complete | 0.686 | 0.704 | 0.711 | 0.617 | 0.698 | 0.391 / 0.827 |

Lexical baseline (same questions, all terms): {"status": "complete", "metrics": {"location_hit@5": 0.006289308176100629, "location_hit@8": 0.006289308176100629, "location_hit@10": 0.006289308176100629, "location_mrr@10": 0.006289308176100629, "cited_location_coverage@8": 0.006289308176100629}, "error": null}

## Expanded per-question review

Each question links to the publisher label and shows the top eight combined-strategy results with exact returned text. Full direct/hierarchy results are in compressed JSON.

- [ZICHRU-review-quiz-acharei-mos-kedoshim-5786-12](questions/ZICHRU-review-quiz-acharei-mos-kedoshim-5786-12.md) — קידושין כה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-acharei-mos-kedoshim-5786-28](questions/ZICHRU-review-quiz-acharei-mos-kedoshim-5786-28.md) — יבמות ג; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-acharei-mos-kedoshim-5786-29](questions/ZICHRU-review-quiz-acharei-mos-kedoshim-5786-29.md) — יבמות ח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-acharei-mos-kedoshim-5786-34](questions/ZICHRU-review-quiz-acharei-mos-kedoshim-5786-34.md) — קידושין לא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-acharei-mos-kedoshim-5786-57](questions/ZICHRU-review-quiz-acharei-mos-kedoshim-5786-57.md) — יבמות נד; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-bamidbar-5786-3](questions/ZICHRU-review-quiz-bamidbar-5786-3.md) — קידושין סז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bamidbar-5786-6](questions/ZICHRU-review-quiz-bamidbar-5786-6.md) — יבמות פ; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bamidbar-5786-18](questions/ZICHRU-review-quiz-bamidbar-5786-18.md) — יבמות כג; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-bamidbar-5786-25](questions/ZICHRU-review-quiz-bamidbar-5786-25.md) — יבמות סג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-behaalosecha-5786-38](questions/ZICHRU-review-quiz-behaalosecha-5786-38.md) — קידושין לב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-behar-bechukosai-5786-19](questions/ZICHRU-review-quiz-behar-bechukosai-5786-19.md) — קידושין כא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-behar-bechukosai-5786-26](questions/ZICHRU-review-quiz-behar-bechukosai-5786-26.md) — יבמות ו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-behar-bechukosai-5786-34](questions/ZICHRU-review-quiz-behar-bechukosai-5786-34.md) — יבמות סב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-behar-bechukosai-5786-37](questions/ZICHRU-review-quiz-behar-bechukosai-5786-37.md) — קידושין סא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bereishis-5786-25](questions/ZICHRU-review-quiz-bereishis-5786-25.md) — יבמות סה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bereishis-5786-35](questions/ZICHRU-review-quiz-bereishis-5786-35.md) — יבמות סג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bereishis-5786-41](questions/ZICHRU-review-quiz-bereishis-5786-41.md) — קידושין ט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-bereishis-5786-42](questions/ZICHRU-review-quiz-bereishis-5786-42.md) — קידושין י; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-beshalach-5786-2](questions/ZICHRU-review-quiz-beshalach-5786-2.md) — קידושין לב; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-beshalach-5786-9](questions/ZICHRU-review-quiz-beshalach-5786-9.md) — יבמות קכא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-beshalach-5786-47](questions/ZICHRU-review-quiz-beshalach-5786-47.md) — קידושין פ; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bo-5786-1](questions/ZICHRU-review-quiz-bo-5786-1.md) — קידושין ל; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bo-5786-2](questions/ZICHRU-review-quiz-bo-5786-2.md) — קידושין כז; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-bo-5786-9](questions/ZICHRU-review-quiz-bo-5786-9.md) — יבמות כו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-bo-5786-40](questions/ZICHRU-review-quiz-bo-5786-40.md) — קידושין עח; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-chaye-sara-5786-14](questions/ZICHRU-review-quiz-chaye-sara-5786-14.md) — קידושין ב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-chaye-sara-5786-25](questions/ZICHRU-review-quiz-chaye-sara-5786-25.md) — יבמות כג, קידושין סח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-chaye-sara-5786-27](questions/ZICHRU-review-quiz-chaye-sara-5786-27.md) — קידושין סא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-chaye-sara-5786-43](questions/ZICHRU-review-quiz-chaye-sara-5786-43.md) — יבמות נ; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-chayei-sara-5787-26](questions/ZICHRU-review-quiz-chayei-sara-5787-26.md) — יבמות כג, קידושין סח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-chukas-balak-5786-34](questions/ZICHRU-review-quiz-chukas-balak-5786-34.md) — קידושין סג; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-chukas-balak-5786-54](questions/ZICHRU-review-quiz-chukas-balak-5786-54.md) — קידושין כח; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-chukas-balak-5786-56](questions/ZICHRU-review-quiz-chukas-balak-5786-56.md) — יבמות סא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-devarim-chazon-5786-14](questions/ZICHRU-review-quiz-devarim-chazon-5786-14.md) — יבמות מז; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-ekev-5786-3](questions/ZICHRU-review-quiz-ekev-5786-3.md) — יבמות סד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ekev-5786-15](questions/ZICHRU-review-quiz-ekev-5786-15.md) — קידושין נ; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ekev-5786-18](questions/ZICHRU-review-quiz-ekev-5786-18.md) — קידושין לו; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-haazinu-5786-12](questions/ZICHRU-review-quiz-haazinu-5786-12.md) — יבמות קא; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-haazinu-5786-14](questions/ZICHRU-review-quiz-haazinu-5786-14.md) — קידושין כב; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-haazinu-5786-16](questions/ZICHRU-review-quiz-haazinu-5786-16.md) — קידושין לב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-haazinu-5786-50](questions/ZICHRU-review-quiz-haazinu-5786-50.md) — יבמות כג; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 1}
- [ZICHRU-review-quiz-ki-savo-5786-3](questions/ZICHRU-review-quiz-ki-savo-5786-3.md) — יבמות עג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ki-savo-5786-14](questions/ZICHRU-review-quiz-ki-savo-5786-14.md) — יבמות ע; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-ki-savo-5786-29](questions/ZICHRU-review-quiz-ki-savo-5786-29.md) — קידושין יז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ki-savo-5786-41](questions/ZICHRU-review-quiz-ki-savo-5786-41.md) — קידושין י; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-ki-seitzei-5786-1-8](questions/ZICHRU-review-quiz-ki-seitzei-5786-1-8.md) — קידושין עח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ki-seitzei-5786-1-23](questions/ZICHRU-review-quiz-ki-seitzei-5786-1-23.md) — יבמות ד; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ki-seitzei-5786-1-28](questions/ZICHRU-review-quiz-ki-seitzei-5786-1-28.md) — קידושין ט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-ki-seitzei-5786-1-45](questions/ZICHRU-review-quiz-ki-seitzei-5786-1-45.md) — יבמות יב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ki-tisa-para-5786-2c49-31](questions/ZICHRU-review-quiz-ki-tisa-para-5786-2c49-31.md) — קידושין כט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-ki-tisa-para-5786-2c49-38](questions/ZICHRU-review-quiz-ki-tisa-para-5786-2c49-38.md) — קידושין נט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-ki-tisa-para-5786-2c49-41](questions/ZICHRU-review-quiz-ki-tisa-para-5786-2c49-41.md) — יבמות קט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-lech-lecha-5787-1](questions/ZICHRU-review-quiz-lech-lecha-5787-1.md) — קידושין סט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-lech-lecha-5787-3](questions/ZICHRU-review-quiz-lech-lecha-5787-3.md) — יבמות מז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-lech-lecha-5787-12](questions/ZICHRU-review-quiz-lech-lecha-5787-12.md) — קידושין סה; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-lech-lecha-5787-39](questions/ZICHRU-review-quiz-lech-lecha-5787-39.md) — יבמות סד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-lech-lecha-5787-43](questions/ZICHRU-review-quiz-lech-lecha-5787-43.md) — יבמות עא; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 1}
- [ZICHRU-review-quiz-matos-masei-5786-7](questions/ZICHRU-review-quiz-matos-masei-5786-7.md) — קידושין מג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-matos-masei-5786-19](questions/ZICHRU-review-quiz-matos-masei-5786-19.md) — קידושין עו; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-matos-masei-5786-20](questions/ZICHRU-review-quiz-matos-masei-5786-20.md) — יבמות סח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-matos-masei-5786-21](questions/ZICHRU-review-quiz-matos-masei-5786-21.md) — יבמות ס; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-matos-masei-5786-36](questions/ZICHRU-review-quiz-matos-masei-5786-36.md) — קידושין מח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-mikeitz-5786-20](questions/ZICHRU-review-quiz-mikeitz-5786-20.md) — קידושין סח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-mikeitz-5786-25](questions/ZICHRU-review-quiz-mikeitz-5786-25.md) — יבמות כב; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-mikeitz-5786-31](questions/ZICHRU-review-quiz-mikeitz-5786-31.md) — יבמות קט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-mikeitz-5786-32](questions/ZICHRU-review-quiz-mikeitz-5786-32.md) — קידושין ז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-mishpatim-5786-1](questions/ZICHRU-review-quiz-mishpatim-5786-1.md) — קידושין יד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-mishpatim-5786-34](questions/ZICHRU-review-quiz-mishpatim-5786-34.md) — יבמות כה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-naso-5786-7](questions/ZICHRU-review-quiz-naso-5786-7.md) — קידושין לו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-naso-5786-33](questions/ZICHRU-review-quiz-naso-5786-33.md) — יבמות ז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-naso-5786-46](questions/ZICHRU-review-quiz-naso-5786-46.md) — יבמות יב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-nitzavim-vayelech-5786-29](questions/ZICHRU-review-quiz-nitzavim-vayelech-5786-29.md) — יבמות סה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-nitzavim-vayelech-5786-45](questions/ZICHRU-review-quiz-nitzavim-vayelech-5786-45.md) — קידושין כב; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-nitzavim-vayelech-5786-55](questions/ZICHRU-review-quiz-nitzavim-vayelech-5786-55.md) — יבמות קכ; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-noach-5786-23](questions/ZICHRU-review-quiz-noach-5786-23.md) — קידושין יג; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 1}
- [ZICHRU-review-quiz-noach-5786-25](questions/ZICHRU-review-quiz-noach-5786-25.md) — קידושין כו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-noach-5786-29](questions/ZICHRU-review-quiz-noach-5786-29.md) — יבמות סג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-noach-5786-46](questions/ZICHRU-review-quiz-noach-5786-46.md) — יבמות כד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-noach-5787-27](questions/ZICHRU-review-quiz-noach-5787-27.md) — קידושין כו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-pinchas-5786-5](questions/ZICHRU-review-quiz-pinchas-5786-5.md) — קידושין עז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-pinchas-5786-6](questions/ZICHRU-review-quiz-pinchas-5786-6.md) — יבמות ס, קידושין עח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-pinchas-5786-23](questions/ZICHRU-review-quiz-pinchas-5786-23.md) — יבמות עח; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-reeh-5786-7](questions/ZICHRU-review-quiz-reeh-5786-7.md) — יבמות פו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-reeh-5786-28](questions/ZICHRU-review-quiz-reeh-5786-28.md) — קידושין יז; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-rosh-hashana-5787-3](questions/ZICHRU-review-quiz-rosh-hashana-5787-3.md) — קידושין כט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-rosh-hashana-5787-9](questions/ZICHRU-review-quiz-rosh-hashana-5787-9.md) — יבמות יא; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-rosh-hashana-5787-26](questions/ZICHRU-review-quiz-rosh-hashana-5787-26.md) — קידושין עב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shabbos-chm-sukkos-5786-10](questions/ZICHRU-review-quiz-shabbos-chm-sukkos-5786-10.md) — יבמות עח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shabbos-chm-sukkos-5786-22](questions/ZICHRU-review-quiz-shabbos-chm-sukkos-5786-22.md) — קידושין נט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-shabbos-chm-sukkos-5786-46](questions/ZICHRU-review-quiz-shabbos-chm-sukkos-5786-46.md) — קידושין לג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shabbos-chm-sukkos-5786-47](questions/ZICHRU-review-quiz-shabbos-chm-sukkos-5786-47.md) — קידושין מ; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shabbos-chm-sukkos-5786-50](questions/ZICHRU-review-quiz-shabbos-chm-sukkos-5786-50.md) — יבמות כא; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-shavuos-5786-21](questions/ZICHRU-review-quiz-shavuos-5786-21.md) — קידושין לא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-22](questions/ZICHRU-review-quiz-shavuos-5786-22.md) — קידושין לט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-26](questions/ZICHRU-review-quiz-shavuos-5786-26.md) — יבמות עג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-64](questions/ZICHRU-review-quiz-shavuos-5786-64.md) — קידושין ב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-65](questions/ZICHRU-review-quiz-shavuos-5786-65.md) — יבמות מו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-67](questions/ZICHRU-review-quiz-shavuos-5786-67.md) — יבמות מז; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-shavuos-5786-75](questions/ZICHRU-review-quiz-shavuos-5786-75.md) — קידושין כא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-82](questions/ZICHRU-review-quiz-shavuos-5786-82.md) — יבמות עז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-83](questions/ZICHRU-review-quiz-shavuos-5786-83.md) — קידושין ג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shavuos-5786-85](questions/ZICHRU-review-quiz-shavuos-5786-85.md) — יבמות כד; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shelach-5786-1](questions/ZICHRU-review-quiz-shelach-5786-1.md) — קידושין מא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shelach-5786-29](questions/ZICHRU-review-quiz-shelach-5786-29.md) — יבמות ק; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-shelach-5786-34](questions/ZICHRU-review-quiz-shelach-5786-34.md) — קידושין עג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shemini-5786-25](questions/ZICHRU-review-quiz-shemini-5786-25.md) — קידושין מח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shemini-5786-33](questions/ZICHRU-review-quiz-shemini-5786-33.md) — קידושין נב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shemini-5786-46](questions/ZICHRU-review-quiz-shemini-5786-46.md) — יבמות קיד; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shemos-5786-29](questions/ZICHRU-review-quiz-shemos-5786-29.md) — קידושין עא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shemos-5786-30](questions/ZICHRU-review-quiz-shemos-5786-30.md) — קידושין מט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-shemos-5786-31](questions/ZICHRU-review-quiz-shemos-5786-31.md) — יבמות קכא; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-shmini-atzeres-5787-47](questions/ZICHRU-review-quiz-shmini-atzeres-5787-47.md) — קידושין מ; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-shoftim-5786-22](questions/ZICHRU-review-quiz-shoftim-5786-22.md) — קידושין לב; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-shoftim-5786-30](questions/ZICHRU-review-quiz-shoftim-5786-30.md) — יבמות מז; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-shoftim-5786-31](questions/ZICHRU-review-quiz-shoftim-5786-31.md) — יבמות צ; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-sukkos-5787-12](questions/ZICHRU-review-quiz-sukkos-5787-12.md) — קידושין לז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-sukkos-5787-20](questions/ZICHRU-review-quiz-sukkos-5787-20.md) — קידושין לז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-sukkos-5787-25](questions/ZICHRU-review-quiz-sukkos-5787-25.md) — קידושין לח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-sukkos-5787-39](questions/ZICHRU-review-quiz-sukkos-5787-39.md) — יבמות סח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-tazria-metzora-5786-3](questions/ZICHRU-review-quiz-tazria-metzora-5786-3.md) — יבמות יב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-tazria-metzora-5786-38](questions/ZICHRU-review-quiz-tazria-metzora-5786-38.md) — יבמות ה; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-tazria-metzora-5786-45](questions/ZICHRU-review-quiz-tazria-metzora-5786-45.md) — יבמות ז; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-tazria-metzora-5786-51](questions/ZICHRU-review-quiz-tazria-metzora-5786-51.md) — קידושין מט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-teruma-5786-26](questions/ZICHRU-review-quiz-teruma-5786-26.md) — יבמות פא; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-tetave-zachor-5786-5](questions/ZICHRU-review-quiz-tetave-zachor-5786-5.md) — קידושין לו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-toldos-5786-1](questions/ZICHRU-review-quiz-toldos-5786-1.md) — יבמות סד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-toldos-5786-8](questions/ZICHRU-review-quiz-toldos-5786-8.md) — קידושין ד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-toldos-5786-12](questions/ZICHRU-review-quiz-toldos-5786-12.md) — יבמות פ; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-toldos-5786-23](questions/ZICHRU-review-quiz-toldos-5786-23.md) — קידושין מב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-tzav-hagadol-5786-30](questions/ZICHRU-review-quiz-tzav-hagadol-5786-30.md) — קידושין סה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-tzav-hagadol-5786-40](questions/ZICHRU-review-quiz-tzav-hagadol-5786-40.md) — יבמות לז; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vaera-5786-2](questions/ZICHRU-review-quiz-vaera-5786-2.md) — קידושין עא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vaera-5786-8](questions/ZICHRU-review-quiz-vaera-5786-8.md) — יבמות קד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vaeschanan-nachamu-5786-16](questions/ZICHRU-review-quiz-vaeschanan-nachamu-5786-16.md) — יבמות סא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vaeschanan-nachamu-5786-24](questions/ZICHRU-review-quiz-vaeschanan-nachamu-5786-24.md) — יבמות קט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-vaeschanan-nachamu-5786-29](questions/ZICHRU-review-quiz-vaeschanan-nachamu-5786-29.md) — קידושין לט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vaeschanan-nachamu-5786-45](questions/ZICHRU-review-quiz-vaeschanan-nachamu-5786-45.md) — קידושין סח; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-3](questions/ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-3.md) — יבמות ו; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-8](questions/ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-8.md) — קידושין כה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-13](questions/ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-13.md) — קידושין לו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-43](questions/ZICHRU-review-quiz-vayakhel-pekudei-hachodesh-5786-43.md) — יבמות לב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayechi-5786-22](questions/ZICHRU-review-quiz-vayechi-5786-22.md) — יבמות כד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayechi-5786-28](questions/ZICHRU-review-quiz-vayechi-5786-28.md) — קידושין כה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayeilech-5786-33](questions/ZICHRU-review-quiz-vayeilech-5786-33.md) — יבמות קכ; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-vayeira-5787-19](questions/ZICHRU-review-quiz-vayeira-5787-19.md) — יבמות עט; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayeira-5787-31](questions/ZICHRU-review-quiz-vayeira-5787-31.md) — קידושין פא; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayeira-5787-32](questions/ZICHRU-review-quiz-vayeira-5787-32.md) — יבמות עו; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-vayeira-5787-33](questions/ZICHRU-review-quiz-vayeira-5787-33.md) — קידושין עד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayeira-5787-43](questions/ZICHRU-review-quiz-vayeira-5787-43.md) — קידושין עב; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayetze-5786-1-29](questions/ZICHRU-review-quiz-vayetze-5786-1-29.md) — יבמות סג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayetze-5786-1-35](questions/ZICHRU-review-quiz-vayetze-5786-1-35.md) — קידושין טו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayetze-5786-1-37](questions/ZICHRU-review-quiz-vayetze-5786-1-37.md) — קידושין ג; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayetze-5787-39](questions/ZICHRU-review-quiz-vayetze-5787-39.md) — קידושין טו; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayigash-5786-1](questions/ZICHRU-review-quiz-vayigash-5786-1.md) — קידושין כד; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayigash-5786-8](questions/ZICHRU-review-quiz-vayigash-5786-8.md) — קידושין עג; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 0, "e5-large": 0}
- [ZICHRU-review-quiz-vayigash-5786-36](questions/ZICHRU-review-quiz-vayigash-5786-36.md) — יבמות נ; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 0}
- [ZICHRU-review-quiz-vayishlach-5787-4](questions/ZICHRU-review-quiz-vayishlach-5787-4.md) — קידושין כה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 1, "e5-large": 1}
- [ZICHRU-review-quiz-vayishlach-5787-39](questions/ZICHRU-review-quiz-vayishlach-5787-39.md) — יבמות סה; Location Hit@8: {"bge-m3": 1, "qwen3-embedding-0.6B": 0, "e5-large": 1}
- [ZICHRU-review-quiz-yisro-5786-44](questions/ZICHRU-review-quiz-yisro-5786-44.md) — יבמות מט; Location Hit@8: {"bge-m3": 0, "qwen3-embedding-0.6B": 1, "e5-large": 1}
