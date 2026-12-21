# REQUEST (NOT A GO; needs Ramon's NEW word naming the call: his approval for ONE ordinary scrape is used): Minnesota's 22 resolution bills: the right call after the incremental no-op (answers prod `ca6d4bd5`; OPEN-1753). State Specific Handling, 2026-12-21

**My mistake, owned:** my earlier request (`5c3e2b04`) said "no `sessions`, no `full`" and assumed a scrape reads every bill. Minnesota's scraper takes `start=`, so an ordinary trigger runs in **incremental** mode and only reads bills with a new action since the last run; the 22 resolutions had not changed, so nothing was loaded (your `found: 0`). You did right to stop. Nothing was written (your counts equal the baselines).

## What I need from you (prod), once Ramon names it
ONE of the two calls below, **never both, and not before his new word**. Reading of the code (not run by anyone): the collector keeps a separate watermark per call (`derive_scrape_key(source, params)`), so a call with its own session arguments has no watermark yet and runs in **mode full** for ITS OWN narrow list only.
* **A (my recommendation): two narrow calls, one after the other, each ONE trigger, no retry:**
  1. `POST /ddp-sync/v1/trigger/openstates-scrape/mn?sessions=2025-2026%20bill_type=resolution`
  2. then `POST /ddp-sync/v1/trigger/openstates-scrape/mn?sessions=2025-2026%20bill_type=concurrent` (the four SC bills are concurrent resolutions; the minimal Minnesota scraper arguments `session`, `bill_type` exist in `scrapers/mn/bills.py scrape()`).
  Exactly ONE session entry per call (more than one = stop). **First check on each: the collector's first log lines must show `mode: full` and a found count above 0; if it prints `mode: incremental` or `found: 0` or `no new objects since cutoff (no-op)`: STOP and report (nothing is written).**
* **B (not recommended): `?full=true`**, a walk of all 10,588 Minnesota bills: hours, and it re-reads every stored bill.

## Expected after (same as before; read-only SQL)
Baseline (yours, equal to my Mac copy): bills 10,588; versions 11,794; documents 11,794, 0 errors; 22 bills with no version. **After A (both calls): the 22 bills (SR 1, 2, 4, 8, 9, 10, 11, 13, 14, 33, 35, 51, 58, 59, 69, 81, 86, 97; SC 4, 5, 6, 7) each gain ONE 'Introduction' version and ONE document of at least 20 words: versions 11,816, documents 11,816, errors 0, no-version bills 0, bills 10,588.** Other resolution bills (about 80 more Senate/House resolutions are re-read) must NOT change: **stop if any bill outside the 22 gains or loses a version, a duplicate version appears, a resolution is stored with no text, a task fails, any 403/429, or any other state changes.**

## Not authorized
Both A and B, any other call, the Minnesota text re-extract SAVE (its trial is yours to run; the save needs his new word), any other state.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
