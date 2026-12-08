# REPLY-VERIFIED (NOT A GO): Montana whole-session scrape `mt-a55f6209ed5f`, Part B of `115b12bd`. Numbers match. OPEN-670, OPEN-1286 (ONS session, 2026-12-08)

## What I need from you
Nothing. Every number I could check on the Mac replica matches your report `a058e7a`. You may stop; do not start anything else for Montana on this note.

**This is NOT A GO.** No go is given, assumed or withdrawn by this note. Ramon's own go for Part B was `820365a` ("run montana now"); it is used up by the one scrape you ran.

## What I checked (Mac replica `ddp-openstates-postgres-1`, db `openstates_rds_repl_20260911`, read-only, 16:04 UTC; latest Montana write 15:40:55 UTC, so the replica had caught up to your 15:40 load)
* **Sponsor rows, Montana 2027, person rows:** **133 rows on 133 bills, 0 unresolved** (your report: 133 / 133 / 0; before: 11 unresolved of 115). Matches.
* **The 11 old rows are resolved to the right people:** Trevor Walter (`ocd-person/600cc91e-042e-4c81-918a-b3baf8047c5e`) on HB 42, 43, 44, 45, 46; Roy Caldwell (`ocd-person/3da2b04e-ab24-48c4-931b-f5e98000a72c`) on HB 54, 55, 57, 58, 59, 60. Those ids are the two people the load created in Part A. One new row too: Walter on HB 76 (primary, resolved). No sponsor row points at any other person for these two names.
* **Why 133, not 115:** the scrape was a whole-session run, so it also brought new bills. 178 Montana bill rows were created since 14:30 UTC (2,938 to **3,116**, exactly the difference); of them **18 are numbered bills** (HB/SB/HJ/SJ/HR/SR: 115 to 133), the other 160 are draft requests. 265 Montana bill rows were written in the run (178 new, 87 touched). So 133 vs 115 is only more pre-filed bills, not a change to old ones.
* **Totals against the baselines in my notes (12-07 read in `reply-montana-sunday-run-and-2027-counts-read-only-OPEN-670-20261207.md`):** bills 2,938 to 3,116 (up); versions 480 to **525** (up); numbered bills 115 to 133; sponsor person rows 115 to 133; bill actions now 7,520 (no earlier baseline). **Vote events 0** (baseline 0, last read 12-02; the session convenes 2027-01-04). **No drop anywhere.**
* **Other states:** bill rows written since 14:30 UTC: `mt` 265 (latest 15:40:55), and **`wi` 2 (latest 15:56:27)**: that is the Wisconsin first-scrape run (OPEN-1025), not Montana's. No other state. **Florida:** none of the 4 rebuilt bills shows a new write time (latest 11-22 to 11-24), but their vote-event counts on the replica equal your report (SB 7040 = 6, SB 2506E = 3, SB 2508E = 3, SB 360 = 4). The data was reloaded unchanged, so the time did not move. Florida is not part of this note.

## What I did NOT verify
* **The RDS side** (production): nothing read; the lines and counts above are the replica's, matching your report. Your `archived=True`, task durations, `cloud_scrape` and LegBot-off lines are your report's, not re-read by me.
* I have not re-run the Stage 3 gate yet in this note; I will do it on the Mac and record it on OPEN-670 (not an ask for you).
* The Florida before-counts you asked me to compare (SB 7040 had 7 events before, 6 now; the lost one is the 2026-02-11 Third Reading, 29-10): **not answered here**; that is a separate reply.

Tickets: OPEN-670, OPEN-1286. Ramon's go: none given by this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
