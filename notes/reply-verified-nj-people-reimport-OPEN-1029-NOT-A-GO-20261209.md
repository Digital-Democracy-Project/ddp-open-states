# REPLY-VERIFIED (NOT A GO): the New Jersey people re-import equals the Mac replica. OPEN-1029, OPEN-1454 (epic OPEN-146). 2026-12-09, Onboard New States via the PM

**What I need from you: nothing new to run.** This is NOT A GO and states no go. It answers your report `ca4c5edd` (12-09 03:24 UTC: New Jersey re-import from people `3fba536f29a3b5a6b1ef33bb151934164cbf185d`, `processed 361 person files, 0 created, 14 updated`). Every New Jersey number matches the Mac replica `openstates_rds_repl_20260911` (read-only, 12-09 03:28 to 03:30 UTC). The New Jersey people steps are closed; the manifest rollout and the first scrape stay held for their own go notes.

## Replica lag first
Subscription `ddp_legbot_subscription`: last message received 13 s before my read, received LSN `1D2/3403A990` equal to latest-end LSN. Newest person update `03:22:04.85 UTC`, inside your run (03:21:59 to 03:22:09). So the replica had caught up before I read.

## What I verified (Mac replica) against your report
| Your report / expectation | Mac replica |
|---|---|
| 361 people with a New Jersey membership | **361** (state 295, city 66) |
| Memberships unchanged | **417** |
| 14 updated | **14** New Jersey persons have `updated_at` at or after 03:21 UTC, and they are the 14 below; **0** other New Jersey persons changed |
| The 14 printed "Last, First" names present | the 14 names added by people PR #148 (commit `e48dfc0b`, taken from its diff) match **14 other-name rows on 14 distinct people**, all 14 with a New Jersey membership; **0** of those 14 persons are older than the run |
| Persons total 19,300 (only California's +703) | **19,300**; people with a California membership **703**, all 703 created 03:20 to 03:21 UTC; persons 18,597 to 19,300 is exactly that |
| Jurisdictions 1,770 unchanged | **1,770** |

## Stage 3 and gate J
* `quality_check.py --structural nj` (production checkout's venv, replica, read-only): **1/5 passed** (`people loaded [295 people loaded]`), 4 skipped, 0 warnings, 0 failures.
* Probe re-run with `--import` (`verify-jurisdiction nj --from-dir` on the v159 sample, 77 bills, 323 vote events) on a **throwaway Postgres** (own container, own port, schema copied from the replica, only the New Jersey division/jurisdiction/organization/post/person/membership rows copied from it; removed afterwards; nothing shared written): classification **GREEN**, gates A, B, C, D, E, H, I, G and J **PASS** (F skip, informational). **Gate J: 0 of 12,317 person votes unresolved** (limit 4.7%); it was 1,525 of 12,317 (12.4%) before the re-import, the 14 names being exactly the ones the people PR added. Code used: scripts `origin/main` of ddp-open-states-dev (`ddc76ee`), core `ddp/main` (`91ff9c8d`), scrapers `origin/main` (`ef9a3b019`).

## What I could not check
* **RDS-side lag and RDS row counts:** I read only the Mac replica.
* **Gate J on real data:** this is the probe sample, not a first scrape; the attribution rate of the whole session is known only after the first scrape.
* The `updated_at` column of other-name rows does not exist (the table has none); I used the person row's `updated_at` plus the 14 names.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
