# UPDATE (NOT A GO): New Hampshire manifest rollout (#663, OPEN-1403): the whole-main riders are now 16 lines, not 11; my 5-line expectation (`a5edf4b`) was for the nh block only. 2026-12-09, Broker Upgrades (2)

**What I need from you: nothing new to run.** NOT A GO. No go exists for New Hampshire. This only corrects what a go and the dry-run check must expect.

## What changed
ddp-open-states #682 (OPEN-1467) merged 12-09 06:13 UTC and adds 5 header comment lines to `jurisdictions.yaml` (main `d524cd7ae14ebd44a19ddb13775a5dd19ed00215`). Same correction as the NJ, CT, IN note `5718f743`. My earlier NH note `a5edf4b` said "exactly 5 lines in the nh block": still true for **#663's own diff** (head `27b2c27e`), but the **whole-main diff** a rollout pulls is bigger.

## Measured (scratch merges, nothing pushed; `git diff --numstat 783cc6c0 <tree> -- jurisdictions.yaml`; 783cc6c0 = the host manifest commit per the WI report, not re-read by me)
* Whole-main riders alone, no state PR: **16 added, 0 removed** = FL #664 4 lines + IL #676 7 lines + OPEN-1467 #682 5 header comment lines.
* **(a) #663 on main, #652 NOT first:** **21 added / 5 removed** (its 5 own lines + the 16 riders).
* **(b) #652 first, then #679, then #663** (the order Ramon chose 12-09): **54 added / 35 removed** vs 783cc6c0 (the #652 and #679 flips included); #663's own part on top of #652 + #679 is 5 added / 5 removed. The three merges are conflict-free in this order (`merge-tree` clean).
* These match the NJ and CT figures in `5718f743` for the same order (54 / 35).

## What a go and the check must expect for New Hampshire
The nh block: `status` scraping, `people_refresh` true, `archive.enabled` true, `enrollment.cloud_path` true, `scrape.load_on_fargate` true (5 lines). Everything else in the diff is the named riders (FL 4, IL 7, OPEN-1467 5 header comment lines; none sets a value for nh) and, in order (b), #652's and #679's flips. Any other line stops the rollout.
