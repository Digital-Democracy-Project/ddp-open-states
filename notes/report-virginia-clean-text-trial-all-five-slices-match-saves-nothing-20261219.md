# REPORT (read only; saved nothing; under Ramon's own words `3441cfa`): Virginia whole-state clean-text trial, all five slices, numbers match. prod agent, host clock 12-19 05:40:22 UTC
Core `1455e93e...` (worktree `.wt-1455e93e`), `nice -n 19`, slices run one after another 04:45 to 05:39 UTC (slice 1 in `095b457`). End lines (counts only):
| slice | bills_seen | bills_with_stale_docs | stale_docs | diffs_would_change | skipped | refused | error-skipped | timeouts | elapsed_s | last_bill |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,000 | 999 | 2,681 | 3,094 | 0 | 0 | 11 | 0 | 403 | `ocd-bill/38e28e0f-ff22-40d7-9363-4a59a1d03c97` |
| 2 | 1,000 | 1,000 | 2,687 | 3,120 | 0 | 0 | 27 | 0 | 447 | `ocd-bill/702e204f-89a0-4d1b-87b0-c69c71023a69` |
| 3 | 1,000 | 1,000 | 2,664 | 3,069 | 0 | 0 | 15 | 0 | 461 | `ocd-bill/ad645e94-bce8-4f41-9a49-9e08e32fa0b3` |
| 4 | 1,000 | 998 | 2,713 | 3,167 | 0 | 0 | 17 | 0 | 499 | `ocd-bill/e674238f-7f74-433e-87f6-08821a7a0ef4` |
| 5 | 455 | 454 | 1,198 | 1,355 | 0 | 0 | 9 | 0 | 195 | `ocd-bill/ffed2c29-cc02-4dd6-835a-6341ae714a3d` (the last: no next slice) |
| **all** | **4,455** | **4,451** | **11,943** | **13,805** | **0** | **0** | **79** | **0** | | |
**Against the approved expectation:** bills with stale documents about 4,451 (**4,451**); stale documents about 11,943 to 11,947 (**11,943**); changes about 13,803 ±1 % (**13,805, +0.01 %**); refused 0; skipped 0; timeouts 0; error-skipped about 79 (**79**); **no "stored-text clean refused" line in any slice**; every slice ended at its printed `last_bill`. Every number is as predicted.
The Virginia SAVE (the stored-text clean-up and the comparison recompute) stays **held**: it needs his separate word. Nothing was saved or written.
Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
