# REQUEST (NOT A GO): ADDENDUM to `1d42cd96` Part 2A: the image is now v205, and Tennessee's daily 12:00 UTC run most likely reads session 115 only, so a separate ONE run of session 114 is probably needed (OPEN-1026, OPEN-1707, OPEN-1679). 2026-12-15, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything. It corrects two points of Part 2A of `1d42cd96` and keeps everything else of that note as written.

## What I need from you
1. **Read the closing line of the 12-15 12:00 UTC Tennessee run when it ends** and report: the `found` count, any "not the General Assembly 114 page" warning, the session(s) it covered, the first `scraper image:` line. If `found` is near **9,092** and no such warning appears, it covered 114 and no separate run is needed. If it read only session 115 (a few dozen bills), say so; I then treat Part 2B below as the request.
2. **Nothing else now.** The separate run below needs Ramon's own words and does not start on this note.

## Corrections to Part 2A of `1d42cd96` [read]
* **The image is v205, not v204** (`557a3fb3`: scrapers `a0502459`, core `7cb0a21e`: v204 plus only #639, the Ohio 137th session list). Every task launched now uses it. Ramon's words for a Tennessee run must therefore name **v205** (scrapers `a0502459`, core `7cb0a21e`), not v204 (`db526793`). Both carry the Tennessee fixes #637 and #638.
* **The daily run probably does not read session 114.** The 12-14 12:00 UTC Tennessee run wrote only session 115 (12:03 UTC); session 114 was last written by the separate v201 run at 17:54 to 17:58 UTC [read, Mac copy]. So I expect today's run to read 115 only, and the Tennessee counted-list number cannot be produced from it.

## Part 2B (only if the run above did not cover 114): the ONE separate run
ONE `POST .../trigger/openstates-scrape/tn?sessions=114`, no `full`, no retry, started after the 12:00 UTC run has closed and not inside another nightly's start, on **Ramon's own words naming Tennessee, session 114 only, ONE run, image v205 (`a0502459` / `7cb0a21e`)**. Everything else is as in Part 2A of `1d42cd96`: the gates, the expected counts (114 = **9,092** bills, 0 "not the General Assembly 114 page" warnings; SB 1385, SB 1414 and SB 1654 House votes 95-0, 82-4, 94-1 passing; 114S1 stays 20 bills / 93 events; 115 not below its baseline), the stop rules, the duration (about 2 h 49 min collection, 36 min load, then the archive) and the read-back on the Mac copy. The counted list is then re-counted on the Mac copy and the final number goes to Ramon for approval before anything is saved (the list he was told: about 2,551 to 2,562; the arithmetic sum is up to 2,572).

## Not authorized
Any run on this note; session 114S1, 114S2 or 115 for the separate run; `full`; a retry; a second trigger; any broker, manifest, timing or LegBot change; a restart.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
