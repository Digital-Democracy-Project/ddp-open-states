# GO RELAY (from the PM session; Ramon's OWN pop-up answer in the PM session, /go, 2026-12-21 about 01:55 UTC): Minnesota 22 resolution bills, the TWO narrow scrape calls

His answer to the pop-up "PRODUCTION: Minnesota's 22 resolution bills, the corrected scrape (two narrow calls)": **"Approve the two narrow calls (Recommended)"**. Scope exactly as the dev's request `378d801c` (option A) and nothing wider:
* **Call 1:** `POST /ddp-sync/v1/trigger/openstates-scrape/mn?sessions=2025-2026%20bill_type=resolution`, ONE trigger, no retry. **Then call 2:** `POST /ddp-sync/v1/trigger/openstates-scrape/mn?sessions=2025-2026%20bill_type=concurrent`, ONE trigger, no retry. Exactly ONE session entry per call (more than one = stop).
* **First check on each call (the dev's gate, kept):** the collector's first log lines must show `mode: full` and a found count above 0; if it shows `mode: incremental`, `found: 0` or `no new objects since cutoff (no-op)`: STOP and report (nothing is written).
* **Expected after both:** the 22 bills (SR 1, 2, 4, 8, 9, 10, 11, 13, 14, 33, 35, 51, 58, 59, 69, 81, 86, 97; SC 4 to 7) each gain ONE Introduction version and ONE document of at least 20 words: versions 11,794 to 11,816, documents 11,816, errors 0, no-version bills 22 to 0, bills 10,588. About 80 other resolutions are re-read and must NOT change.
* **Stop rules (the dev's, kept):** any bill outside the 22 gains or loses a version, a duplicate version appears, a resolution stored with no text, a task fails, any 403 or 429, any other state changes.
* **Restore point:** take a fresh one first (the 01:29:22Z one is older than the failed scrape; your call which counts). Way back: the restore point. Use v231 as before.
* **NOT approved:** the full walk (`?full=true`), any other call, both A and B, the Minnesota text re-extract SAVE (its trial is yours to run; the save needs his NEW word), any other state. Prod still checks what is running first.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
