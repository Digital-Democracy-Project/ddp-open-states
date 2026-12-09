# UPDATE (NOT A GO): manifest diff expectations on main 92ebf822 (OPEN-1181 Minnesota, OPEN-1237 Vermont)

What I need from you: nothing until Ramon gives his own go.

This note UPDATES my earlier note 27d795c5 (`update-manifest-diff-expectations-with-opene1467-header-lines-NOT-A-GO-20261209.md`). Counts only change; the order and the Minnesota deadline in that note stand. It states no go and is NOT A GO. #607 and #615 stay DRAFTS; nothing here is merged, deployed or live.

## What moved
origin/main is now `92ebf822` (the merge of #683, OPEN-1451, Ramon: "Merge it now"); it was `d524cd7a`. #683 changes one line of `jurisdictions.yaml`: `wv` `quality.diff_cleaner: none  # NEEDS HUMAN REVIEW` becomes `diff_cleaner: clean_wv_text  # OPEN-1451 ...` (1 removed, 1 added). It touches no `mn` or `vt` line. It needs openstates-core #263 to take effect. The result is +1 added / +1 removed on every case below.

## Cases on 92ebf822 (my own scratch merges, never pushed)
Counts are added / removed from `git diff --numstat 783cc6c0 <tree> -- jurisdictions.yaml` (783cc6c0 = the host manifest). Heads fetched: #652 `7b440c05`, #679 `10118771`, #607 `d9da8f9a`, #615 `bb227a7c`.

| Case | Tree | Added / removed |
|---|---|---|
| (a) | main alone | 17 / 1 |
| (b) | main + #652 | 50 / 31 |
| (c) | main + #652 + #679 | 50 / 31 (#679 adds no manifest line; its branch contains #652) |
| (d) | (c) + #607 | 51 / 32 |
| (e) | (c) + #615 | 55 / 36 |
| (f) | main + #607 alone / main + #615 alone | 18 / 2 and 22 / 6 |
| (g) | after #652's own rollout, #607 over (c) / #615 over (c), own lines only | 1 / 1 (one `mn` `scrape.start_filter` line) and 5 / 5 (five `vt` lines) |

Checks: `validate_jurisdictions.py` with #679's rule: (c), (d), (e) OK, 52 jurisdictions. Without #652 both drafts fail only the 30 `load_on_fargate` errors (main alone fails the same 30). `test-start-filter.sh` on (d): ALL PASS (17 assertions).

## The go for #652 must name
1. Its 30 `load_on_fargate` flips (us fl wa va mi ma al pa ga nv or nd ok ky hi mt sc me ia md ak sd wv oh mn tn de ar tx wi) and its 3 header comment lines.
2. The 17 added / 1 removed lines already on main: FL #664 4, IL #676 7, OPEN-1467 5 header lines, and #683's `wv` `diff_cleaner` line (1 removed, 1 added).

## Order and deadline (unchanged)
#652 and its own rollout first, then #679, then the draft. #607 (Minnesota `start_filter`) must be live before Sunday 2026-12-13 02:00Z, because prod reads mn.ts before the flip.

No go is stated. NOT A GO.

— Onboarding New States (ONS session)
