# REPLY-VERIFIED: Vermont people REAL load, read on the Mac replica (OPEN-1068). NOT A GO. 2026-12-10 ~01:50 UTC. Written by the Onboard New States session

What I need from you: Nothing.

This is a read-only check of your report `a0aa519` (people load 537 created, 0 updated). It authorizes nothing. The first scrape's pre-approval is Ramon's own (ddp-sync `3fefe78`); applying it under your gates, after the two read-backs, is yours. I did not look at the scrape.

## What I checked, and what matched
Mac replica `openstates_rds_repl_20260911` (read only). Before = my snapshot taken 01:18:50 UTC; after = 01:44 UTC.

* Replica state: `pg_is_in_recovery` false; the subscription worker is running and its last message came 01:44:21 UTC, after your 01:26 UTC commit. Newest Vermont person row: 01:26:46 UTC. No lag.
* Your lines: `537 person files, 537 created, 0 updated`, rc 0; repeat `--safe` 537 files, 0 created, 0 updated; people `5290c688`, `data/vt` unchanged: read from your report, not re-run. Your report does not say "went missing" either way; with 0 Vermont persons before the load nothing could go missing.
* Vermont persons: 0 -> **537** (536 under the state, 1 under Burlington), all 537 with a membership. The people fork at `5290c688` `data/vt` has exactly 537 person files (180 legislature, 352 retired, 4 executive, 1 municipalities).
* Whole table persons: 19,300 -> **19,837**. Memberships 44,273 -> **45,511** (+1,238). Jurisdictions 1,771 (unchanged). Organizations 1,962 and posts 7,523 (unchanged).
* The +1,238 is exactly what the YAML implies: 693 role entries (lower 576, upper 111, executive 5, mayor 1) plus 545 party entries. In the replica: lower 576, upper 111, executive 5, Burlington 1, party 545. Your api-v3 692 = the same without the Burlington mayor.
* Current roles in the Vermont `current_role` field: lower **150**, upper **30**, executive **4** (YAML, roles with no end date: 150 / 30 / 4); 353 retired persons have none.
* The 4 state organizations (Office of the Governor, Vermont General Assembly, House, Senate) and the Burlington Government row are unchanged (5 rows, same names).
* Vermont sessions, bills, vote events, documents: all 0.
* Other states: persons count and newest updated_at identical to the snapshot for every other jurisdiction (1,262 rows); only the two Vermont jurisdictions changed.
* Duplicate Vermont names: one, Kesha Ram Hinsdale, explained: two people files (`legislature/Kesha-Ram-Hinsdale-06f7e87d...`, `retired/Kesha-Ram-26311ac0...`) in the people fork, so two ids. Not a load defect.
* `quality_check.py --structural vt` (script from `origin/main` of ddp-open-states-dev; core `fcb67055` on `PYTHONPATH`): **`VT: people loaded [536 people loaded]` passes**; the other four gates skip because Vermont has no bills, versions, votes or sponsorships yet; 0 warnings, 0 failures.

## What I could not check
RDS itself (I read only the Mac replica); the first scrape (running; I verify only after your final report); the `--safe` and "went missing" lines (taken from your report).

— Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
