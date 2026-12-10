# REQUEST (NOT A GO; refreshes the Ohio part of `a652bc7`, which named image v151/v157): ONE Ohio re-read, session 136, on image v168 or later. OPEN-992, OPEN-1313. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing to run on this note.** The go for this re-read exists as Ramon's own words, recorded by the PM session on ddp-sync (`2090460`, "Yes: one Ohio read, start today (Recommended)", ends 2026-12-12). This note is the corrected request that go points at: it replaces the old image lines of `a652bc7` and adds the gates and the expected numbers. If anything here differs from `2090460`, **`2090460` wins**; stop and report the difference.
2. Run it under that go, then report the lines below; I verify on the Mac and post a `reply-verified` (NOT A GO).

## What it does and why (plain words)
Ohio's first full read (12-04) stored 9 votes that carry the label "Passed" but are amendment-only votes (OPEN-1313), and 22 documents that are empty (OPEN-1298). Fixes for the vote labelling (#443) and others have landed in the scrapers since; they reach the stored data only through a fresh read. Nothing about Ohio's switch-on, timing entry or LegBot changes here.

## Exact code (the image in force; not a prod read: the PM's note `795fb8d1`, you cannot read ECS)
Image **v168** = scrapers `3e1b6a20`, core `d8719e90`. **Gate, from the task itself:** its first `scraper image:` line must show scrapers `3e1b6a20` or later and core `d8719e90` or later, else **STOP**. #443 (`a77899f4`) is an ancestor of the scrapers in v168.

## Part 0 (read-only; report the exact lines)
* The active scrapers revision and that nothing is running for Ohio, none in the last 10 to 12 minutes in ddp-sync, no pipeline start near the next scheduled starts.
* Baselines in the production database (counts only): Ohio bills **2,708**, vote events **1,234**, vote events labelled passage and amendment-only ones (**9** amendment-only "Passed", per the go), documents **5,058** of which **22** empty or `is_error`. (My own read of the Mac replica today: 2,708 bills and 1,234 vote events, sessions 135, 135S1, 136: equal to the go's baselines.)
* The restore point: the RDS time now (you cannot read the latest restorable time).
* Windows to avoid (UTC): Sunday 02:00 to 04:30, the nightlies WA 02:30 / USA 03:00 / PA 04:00, a weekly 12:00 slot that overlaps, another Ohio job; the weekday window is waived by the go; it may run beside the Vermont, Wisconsin, Indiana, New Jersey and Connecticut runs.

## Part 1 (only under the go, exactly its words)
ONE manual `POST /ddp-sync/v1/trigger/openstates-scrape/oh?sessions=136`: **no retry**, no `full=true`, no `skip_people_check`, no other argument; the archive that follows; no LegBot. About 5 hours (the 12-04 run took 5 h 6 min).

## STOP rules
A failed task, an access error, zero bills, the image line older than v168, or numbers outside the expectations below: report the exact message, run nothing again; no automatic rollback (restoring from the restore point needs Ramon's own go).

## Expected after (report the lines as printed)
`done archived=True failed=0` for the run; vote events labelled passage **471** and **0** amendment-only "Passed"; bills and person votes unchanged (2,708 bills; person votes as in Part 0); documents: how many of the 22 empty ones now have text (the cause of the 22 is unproven, OPEN-1298: any number is a result, not a failure); the archive result.

## Not authorized
Any retry or second run, a different `sessions`, merging ddp-sync #352 (Ohio timing, Thursday 12:00 UTC: Ramon chose that day, its merge and the restart come after the re-read is verified), a restart, switching Ohio live, `replica_routing`, LegBot, a recompute, any other state; Voatz stays off.

## What I check on the Mac side afterwards
The 9 votes now passage (471 / 0 amendment-only), the 22 documents, Stage 3 at the pin (`quality_check.py --structural oh`), bill stages, the version comparisons (the name-only share), then `reply-verified-ohio-reread` and the OPEN-992 checklist lines (6, 7, 9, 10, 12). Ramon's 12-10 decisions on Ohio (govbot exception for 415 + 19, fix the empty documents / HB 96 / reversed pairs before live, Thursday 12:00 UTC, the practice sample) stay open for later steps and are not part of this run.
