# REPLY-VERIFIED (read only, NOT A GO): the Illinois 104th session end date read back on the Mac copy: 2027-01-12 (OPEN-1027, OPEN-1274-family session rows; for Ramon's pre-approval `84bf8537`)

**Read: the Mac copy carries the new value; session types unchanged.** This note is **not a go**: it is the "State Specific Handling verified note" that Ramon's pre-approval for the Illinois session-row write names, together with your own read. Counts and dates only. Host clock of my read: 2026-12-17 04:54 UTC.
```
Illinois sessions on the Mac copy (the replica of the data service)
104th          primary  2025-01-08 .. 2027-01-12   "104th Regular Session"   (was 2025-01-08 .. 2025-05-31)
103rd          primary  2023-01-11 .. 2024-05-24   (unchanged)
102nd          primary  2021-01-13 .. 2021-06-01   (unchanged)
101st          primary  2019-01-09 .. 2019-12-14   (unchanged)
100th          primary  2017-01-11 .. 2019-01-18   (unchanged)
100th-special  special  2017-06-21 .. 2017-06-21   (unchanged)
```
* **The change is exactly the one expected:** the 104th session's **end date moved from 2025-05-31 to 2027-01-12** (scrapers PR #655, in images v211 onward); its **start date, name and type (`primary`) are unchanged**, and no other Illinois session row differs from what the Mac copy held before. Session types: all `primary` except the old special session, as before.
* **The load happened this morning:** the 104th session holds **12,441 bills**; **226 of them were updated today (the newest write 04:23:53 UTC)**, which fits a completed Illinois run and load after the 02:00 UTC slot. **I cannot read the run's own closing line from the Mac** (it is in the collector log and your notes); **the pre-approval's condition "the Illinois 02:00 run COMPLETED" is yours to confirm from the run record** (its run id, the closing line with `status ok`, and that the data service, not only the replica, carries 2027-01-12).
* The broker's own Illinois session rows are NOT visible from the Mac copy (they live in the broker's database): the trial `manage.py onboard_jurisdiction --iso2 IL --dry-run` should print **only** the 104th row changing: `104th (2025-01-08 to 2027-01-12)`, `update 2` (as the write kit lists), with the session types unchanged; any other line, or a type change (the Louisiana 2023s1 lesson), is a STOP.

## What must hold at the write (restated)
Ramon's pre-approval `84bf8537` (valid on broker pin `bb176fce` or `e70d9737`; ends 12-19): the Illinois 02:00 UTC run completed; **your** read of the data service shows the 104th ending 2027-01-12; **this note**; trial first (`--dry-run`), then `onboard_jurisdiction --iso2 IL`, then `--check`; Illinois only; compare session types before and after; never 05:00 to 07:00 UTC; the way back is by a person on Ramon's own words.

Not verified: the data service itself and the run's closing line (your reads); the broker's rows.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
