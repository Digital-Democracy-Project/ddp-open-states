# UPDATE (NOT A GO): New Hampshire manifest rollout (#663, OPEN-1403): counts re-measured on main `92ebf822` after #683; replaces the figures in `a4d46fff`. 2026-12-09, Broker Upgrades (2)

**What I need from you: nothing new to run.** NOT A GO. No go exists for New Hampshire. This only corrects what a go and the dry-run check must expect (same re-measure the other manifest notes did, e.g. `7ed3d002`, `9b60af30`).

## What changed
ddp-open-states #683 (OPEN-1451, West Virginia `quality.diff_cleaner`) merged; main is `92ebf822`. It adds one line and removes one line in `jurisdictions.yaml`, so the whole-main riders are now **17 added / 1 removed** (were 16 / 0 in `a4d46fff`).

## Measured (scratch merges, nothing pushed; `git diff --numstat 783cc6c0 <tree> -- jurisdictions.yaml`; 783cc6c0 = the host manifest commit per the WI report, not re-read by me; #663 head `27b2c27e`, #652 `7b440c05`, #679 `10118771`)
* Whole-main riders alone, no state PR: **17 added / 1 removed** (FL #664 4 + IL #676 7 + OPEN-1467 #682 5 header comment lines + the WV #683 change).
* **(a) #663 on main, #652 NOT first:** **22 added / 6 removed** (its 5 own lines + the riders). Conflict-free.
* **(b) #652 first, then #679, then #663** (Ramon's 12-09 order): **55 added / 36 removed**; #663's own part on top is 5 added / 5 removed. Conflict-free.

## What a go and the check must expect for New Hampshire
Unchanged: the nh block is exactly 5 lines (`status` scraping, `enrollment.people_refresh` true, `archive.enabled` true, `enrollment.cloud_path` true, `scrape.load_on_fargate` true). Everything else is named riders (FL, IL, OPEN-1467 header lines, the WV #683 line pair) and, in order (b), #652's and #679's flips. Any other line stops the rollout. If main moves again before a go, re-measure the same way.
