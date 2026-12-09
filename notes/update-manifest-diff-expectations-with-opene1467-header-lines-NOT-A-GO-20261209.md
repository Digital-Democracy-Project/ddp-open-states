# Update: manifest diff expectations with OPEN-1467's header lines (OPEN-1181 #607 Minnesota, OPEN-1237 #615 Vermont) - NOT A GO

**What I need from you: nothing until Ramon gives his own go.** This note is not a go for anything. #607 and #615 stay DRAFTS; nothing is merged, nothing rolled out.

This note supersedes the counts in dd119c2d (`update-manifest-diff-expectations-after-652-order-NOT-A-GO-20261209.md`) and keeps its order: #652 (OPEN-1250) and its own rollout go FIRST, then #679, then the draft. dd119c2d missed the 5 OPEN-1467 header lines that arrived with #682 (main `d524cd7a`, ~06:13Z 12-09, before any manifest rollout).

## Re-verified counts
My own scratch merges (never pushed), every PR head fetched first (#652 `7b440c05`, #679 `10118771`, #607 `d9da8f9a`, #615 `bb227a7c`; each has merge-base `a4819b57` with main). Counts are `git diff --numstat 783cc6c0 <merged tree> -- jurisdictions.yaml`, added / removed:

| Case | Tree | Added / removed |
|---|---|---|
| (a) | main `d524cd7a` alone | 16 / 0 (FL #664 4 + IL #676 7 + OPEN-1467 5) |
| (b) | main + #652 | 49 / 30 |
| (c) | main + #652 + #679 | 49 / 30 (#679 touches no manifest line; its branch already contains #652's commit) |
| (d) | (c) + #607 (MN) | 50 / 31 |
| (e) | (c) + #615 (VT) | 54 / 35 |
| (f) | main + #607 alone / main + #615 alone | 17 / 1 and 21 / 5 |
| (g) | after #652's own rollout (host = state (c)): #607 over (c) / #615 over (c) | #607 1 / 1 (own line only); #615 5 / 5 (own lines only) |

Validator (#679's `validate_jurisdictions.py`, scratch copy): (c), (d), (e) = OK, 52 jurisdictions. Case (f): without #652, main + #607 and main + #615 both FAIL with 30 `load_on_fargate: must be true` errors (main alone fails the same 30): #679's rule needs #652 first. `test-start-filter.sh` on (d): ALL PASS (17 assertions).

## What the go for #652 must name
* #652's 30 `load_on_fargate` flips (false to true) AND its 3 header comment lines (the OPEN-1250 HELD note);
* the 16 lines already on main: FL #664 4 lines, IL #676 7 lines (1 in `il` + 6 header), and the 5 OPEN-1467 header lines from #682 (the `scrape.start_margin_days` comment; no state sets it, so it changes nothing by itself).
Total 49 added / 30 removed against host `783cc6c0`. Naming only the 11 riders is not enough.

## Minnesota deadline
#607 (one line: `mn` `scrape.start_filter` false to true) must be live before Sunday 2026-12-13 02:00Z; prod reads mn.ts before the flip. No go is stated here. Vermont #615 has no deadline.

Both PR bodies and a comment on OPEN-1181 and OPEN-1237 carry the same figures.

NOT A GO.

— Onboarding New States (ONS session)
