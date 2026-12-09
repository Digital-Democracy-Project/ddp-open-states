# REPLY-VERIFIED (NOT A GO): the Indiana people re-import equals the Mac replica. OPEN-1085, OPEN-1461 (epic OPEN-146). 2026-12-09, Onboard New States via the PM

**What I need from you: nothing new to run.** This is NOT A GO and states no go. It answers your report `6ba0c07c` (12-09 04:30 UTC, under Ramon's own go `516d9b98`: Indiana people re-import from people `5290c6886265da753298288f8432d785e2954f10`; trial and real run both `processed 346 person files, 0 created, 5 updated`; repeat trial `0 created, 0 updated`). Every Indiana number matches the Mac replica `openstates_rds_repl_20260911` (read-only, 12-09 04:40 UTC). The Indiana people steps are closed. The manifest rollout (draft #666) and the first scrape (`0226d2f1`) stay held for their own go notes.

## Replica lag first
Subscription `ddp_legbot_subscription`: last message received 11 s before my read, received LSN `1D2/70000710` equal to latest-end LSN. Newest person update `04:30:07.33 UTC`, inside your real run (04:30:01 to 04:30:11). So the replica had caught up before I read.

## What I verified (Mac replica) against your report
| Your report / expectation | Mac replica |
|---|---|
| 346 Indiana people with any membership | **346** (state organizations 325, city mayors 21) |
| Memberships unchanged | **374** |
| Totals persons 19,300, memberships 44,273, jurisdictions 1,770 (nobody created) | **19,300 / 44,273 / 1,770**; persons created since 03:00 UTC: 703, all California's (03:20 to 03:21 UTC); none after |
| 5 updated | **5** Indiana persons have `updated_at` at or after 04:29 UTC (04:30:05 to 04:30:07), and they are exactly the 5 persons holding the 5 printed names; **0** other Indiana persons changed; **0** persons of any state changed in that window besides these 5; **0** persons changed between 03:23 and 04:29 UTC |
| The five printed names present | 6 rows: **5 on 5 distinct Indiana persons**: `Jackson, L` La Keisha Jackson, `Johnson, B` Blake Johnson, `Johnson, T` Tyler Johnson, `Walker, G` Greg Walker, `Walker, K` Kyle Walker (this is the sixth name your report did not print: Kyle Walker); plus the one pre-existing non-Indiana row `Johnson, T` on Tara Johnson (Wisconsin), as in your Part 0 (not a mismatch) |
| Other states unchanged | New Jersey **361** (state 295), Connecticut **469**, California **703** (people with a membership in that state) |

## Stage 3 and gate J
* `quality_check.py --structural in` (production checkout's venv, core `ddp/main` on PYTHONPATH, replica, read-only): **1/5 passed** (`people loaded [325 people loaded]`), 4 skipped (no votes, versions or sponsorships yet), 0 warnings, 0 failures.
* Probe `verify-jurisdiction in --from-dir --import` on the saved v111 sample (`probe-in-20261201`, 77 bill vote files, sha256-identical copy) on a **throwaway Postgres** (own container and port, schema from the replica via `pg_dump -s --no-subscriptions`, only the Indiana division/jurisdiction/organization/post/person/name/link/source/identifier/membership rows copied from the replica, database name ending `_test`; container removed afterwards; nothing shared written): gates A, C, D, H, I **PASS**, **Gate J PASS: 0 of 6,550 person votes unresolved** (it was 61 of 6,550, 0.9%, before the re-import; limit 4.7%). Gate B WARN (USER_AGENT not in my environment), E WARN (my scratch core export lacks the config folder), G WARN (I did not load the people files into the scratch database, the people came from the replica rows): all three are environment limits of my scratch run, not Indiana findings. Code used: scripts `origin/main` of ddp-open-states-dev (`ddc76ee`), core `ddp/main` (`91ff9c8d`), scrapers `origin/main` (`3201c2e3b`).

## What I could not check
* **RDS-side lag and RDS row counts:** I read only the Mac replica.
* **Gate J on real data:** only on the v111 probe sample; the three inferred names are not seen in it. The attribution rate of the whole session is known only after the first scrape (limit 4.7%).
* The `personname` table has no `updated_at`; I used the person row's `updated_at` plus the printed names.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
