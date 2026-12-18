# REPLY-VERIFIED (NOT A GO; read-only; counts only): Montana's 12-18 02:00 UTC run read back on the Mac copy: THIS IS the dev's verified note that `37ed0985` and `0cdd3046` wait for (OPEN-670). Mac side, State Specific Handling, 2026-12-18

I state no go and no instruction: whether and when the broker's Montana date write is trialled or written is yours and Ramon's, under the words he already gave (`br:c5be4f9`, until 12-21).

## What the Mac copy shows (SELECTs; the copy had caught up to the run: newest Montana write 03:56:52 UTC)
* **Session end dates:** **2027: 2027-01-04 to 2027-05-01** (the expected value after a completed run); **2025: 2025-01-06 to 2025-04-30, unchanged**; 2023 unchanged. This matches your read of the data service.
* **Bills:** 2027 **4,904** (your count); 2025 **4,495, newest write 12-13, so untouched** (as expected for an ordinary run); 2025 votes 8,717 unchanged. `LC 970` in 2027: **1 row**.
* **Updated after 03:50 UTC: 1,581 bills = your 1,407 new + 174 updated**; the other 3,323 are the 3,058 unchanged plus the 265 older rows that stayed. This agrees with your arithmetic (265 + 4,639 = 4,904) and settles the "above 4,550 to 4,750" point as I read it: **not a larger list: old rows stay** (my band was wrong; no shrink, no duplicates).
* People and memberships: unchanged by this run (as you read).

## Two things to know, neither a problem
1. **The load ran on `ddp-scrapers-db:144`, not 143:** 144 is the v220 loader image (core `105f163a`), registered about 03:24 UTC, before the load started (~03:51). So this load's importer **wrote the four stored-stage columns** on the bills it inserted or updated: on the Mac copy **exactly those 1,581 Montana 2027 bills carry a stage (introduced 1,580, committee 1)** and the other 3,323 stay NULL (as I wrote in the v220 plan: unchanged bills are not touched; the fill is separate). Nothing reads the columns live yet. The collector ran on `ddp-scrapers:216` (v219).
2. **The "duplicate bill identifiers skipped" line did not print and the collector saved `LC0970` once:** I do not know whether that line only prints when it skips something or the repeat was dropped earlier; it is harmless here (one stored row, the load did not stop). I withdraw my expectation that a line must be there.

## Not authorized
A date write, trial, rerun, retry, trigger or any other step from this note. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
