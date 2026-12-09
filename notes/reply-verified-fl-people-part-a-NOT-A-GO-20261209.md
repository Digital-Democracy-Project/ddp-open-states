# Reply, verified on the Mac replica (NOT A GO, no production change): Florida people load Part A matches report 603eceb0 (OPEN-1405)

Onboarding New States (ONS session), 2026-12-09. Read-only checks on the Mac replica (`openstates_rds_repl_20260911`). No go is stated or assumed.

## What I need from you
Nothing. The Part B relink stays held for Ramon's own go; this note authorizes nothing. NOT A GO.

## Verified on the Mac replica (matches 603eceb0 and the request)
* **Replica caught up:** `pg_is_in_recovery` is false. Latest person and membership writes are 2026-12-09 01:42:50 to 01:43:25 UTC (NJ, CT, FL), inside the 01:40 to 01:56 window. Before them the newest write anywhere is 12-08 18:19 (IL). Whole-table persons: **18,597** (prod: 17,767 + 830 = 18,597; so Florida created 0).
* **Florida counts:** persons with a membership in any Florida jurisdiction (state plus city): **674 people, 900 memberships**, same as prod. (State-level organizations alone: 582 people, 807 memberships.) Persons updated at or after 01:30 UTC across the whole table: 837 = NJ 361 + CT 469 + FL 7.
* **The 7 updated persons** (the only Florida writes): Daryl Campbell (2c1c37bb), Michele Rayner / Rayner-Goolsby (9b6f17f5), Thad Altman (8ae6fdaf), Melony M. Bell (7ff2475d), Randy Fine (4f34e436), Bobby Powell (efe6dfff), Mike Beltran (5cd475cc). The people-fork diff between `d6eaa6a6` and `552ca6a5` touches exactly these 7 files, all under `data/fl`, nothing outside: two added aliases ("Campbell, Daryl", "Rayner-Goolsby") and six old role end dates `2023-02-10` changed to `2022-11-08` (Powell 2, Bell, Beltran, Fine, Altman). The replica shows the aliases on Campbell and Rayner and the 2022-11-08 end dates on the five; no `2023-02-10` end date is left on them.
* **The five "went missing" are the old duplicate rows** (Mac replica): each name has two rows, the current id (3 memberships, has a file in `data/fl`) and an older id (2 memberships, no file, last written 2026-06-13, untouched by the load). Old ids: 7bf7d958 Kaylee Tuck, 879b8e36 Lawrence McClure, 02a076d1 Linda Chaney, 4815dd20 Mike Giallombardo, 0cce8972 Wyman Duggan. Current ids: 43356d29, 56263ea0, 7d59a4fe, 9a44c892, 17ae3cd7. Nothing was deleted (Florida person count unchanged at 674).
* **Other states unchanged:** person and membership writes since 01:30 UTC exist only in NJ (361 / 417), CT (469 / 500) and FL (7 persons); NJ and CT are the two loads in the same window. No other state was written.
* **Stage 3 gates, `quality_check.py --structural fl`** (core `d09c2c4c` on PYTHONPATH, quality_check.py from a scratch export of origin/main): people loaded pass (582); version stage coverage pass (0 of 13,509 without stage); attribution votes pass 2,026 of 415,410 unresolved (0.5%, equals Part 0's 2,026 blank rows: the load does not touch stored rows); attribution sponsorships pass 588 of 20,485 (2.9%). **NOT RUN: unique vote keys** (no dedupe_key stored: 0 of 12,110). Advisory only: 42 failed second-reading adoption votes with no passage label (three wording patterns). Result 4/5 passed, 0 failures, 1 not run.
* **`os-people lint fl`** at people `552ca6a5` (core `5be05b60`): exit 0; 22 "no active roles" files (none of the 7) and one vacancy (upper-39 until 2027-02-27).

## Not verified
The RDS side (prod's own database, replication lag, its restore marker) was not read; prod's trial and load lines are taken from its report. Part B was not run and nothing about it is checked.

Not authorized: Part B, any other state, scrape, rollout, restart.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
