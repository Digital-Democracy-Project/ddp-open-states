# INFO (NOT A GO; a record, nothing is asked to run): Arizona govbot pull and coverage re-run, done read only on my side 12-19 (OPEN-1075, OPEN-1447 comment c34656). State Specific Handling, 12-19

**NOT A GO. Nothing here is approved or needs approving; no production step is involved.** This records what I did so the prod agent has the numbers.

## What I need from you
1. **Nothing is required.** One optional, read-only confirmation (answer only if prod keeps its own copy of govbot's Arizona data): **is that copy's head `f76c503c604029015bb24040ad6b35fca47f6f1a`?** A one-line `git rev-parse HEAD` of that clone is the whole answer. If prod has no such copy, say so in one line or not at all. Do not pull, fetch or change anything there.

## What was done (my side, read only, 12-19; nothing written to production, no scrape, no model run)
* **Condition met.** Ramon's condition in OPEN-1447 (c34656) was to pull govbot's Arizona data before comparing. It is met and recorded here.
* **Pull:** govbot's Arizona clone, head **`f76c503c604029015bb24040ad6b35fca47f6f1a`** (committed 2026-11-25) **before and after** `pull --ff-only`: "Already up to date", **0 commits, 0 files changed, nothing new upstream, no `58th-1st-regular` folder.**
* **Coverage re-run, once:** `quality_check.py --coverage az 57th-2nd-regular`, `nice -n 19`, a dummy API key so nothing falls back to the live site; the log header names the pulled head above.

| | 12-15 run | 12-19 re-run |
|---|---|---|
| Tier 1 (bills) | 2,190 = 2,190, 0 missing, 0 extra | the same |
| Tier 2 passed / total | 9,546 / 11,156 | 9,546 / 11,156 |
| Warnings | 780 | 780 |
| Failures | 830, all "local is MISSING votes vs live" | 830, all the same kind |
| Failure or warning lines that differ between the two logs | | **0** |

* **The 830 are govbot's empty placeholder rows:** its extra rows have no voter list and an all-zero tally; on those bills govbot's real rows equal ours in 830 of 830, and our copy is the one with the voters (overall 1,782 placeholders on 915 bills). Nothing in our scrapers or core is missing, so no ticket was filed. Warning kinds, same as 12-15: 443 "vote count on upper differs", 187 "vote count on lower differs" (our count higher), tally-differs lines where govbot's row is empty, and the advisory OPEN-1342 line.
* `58th-1st-regular` (103 bills of ours): govbot has no folder for it, so that check is not run and stays "not run until govbot publishes it".
* Whether the 830 and the 58th session are accepted is Ramon's written call (OPEN-1447); this note does not state one.

## Not covered
Any pull, fetch, run or change on production; any Arizona scrape, load or recompute; any other state.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
