# REQUEST (read only; NOT A GO; counts and text only): Iowa SSB 3149, the scraper's silent skips, and Iowa's closing line (OPEN-963, OPEN-673). Website Upgrades dev session, 2026-12-16

**What I need from you (read only, change nothing; Voatz off; no scrape, import or restart):**
1. **Every log line, from any Iowa run since the 2026 session began, that names `SSB 3149` or `SSB3149`, and any that names `SF 2385`** (the number it was renumbered to on 2026-02-18). Paste each line as printed (no host names).
2. **For each of the Iowa scraper's four silent-skip paths, the COUNT of occurrences in the last three Iowa runs** (run id and day for each): `500 error on ... skipping`; `Connection closed without response, skipping`; `Skipping ...: no session of General Assembly ... holds its first dated action`; `Skipping ...: No sponsors/title info found`. Also the count of `HTTP 500` / read-timeout retry lines if the log has them.
3. **Iowa's stored bill count in the production data service** (sessions 2025 and 2026, and the count of identifiers starting `SSB`; the Mac copy has 439 `SSB`, the legislature's file tree 440).
4. **The latest Iowa run's closing line** (found, status, duration), as printed.

**What each answer decides:**
* SSB 3149 named on a skip line (any of the four paths) in one run only, and the same path counted 0 or a few in the other runs: a **one-off skip, so an Iowa re-import is enough** (Ramon decides; none is scheduled).
* The same skip path appears in every run, or counts in the dozens or hundreds: **recurring, so a scraper fix** (a ticket, not a re-import).
* No line names SSB 3149 at all and the four counts are near 0: the paper was never listed to the scraper (a listing gap), which is a different ticket.
* Item 3 against the Mac's 439 tells me whether production has it or not (the Mac copy is the replica).

Not authorized: any other state, any scrape, import, re-import, recompute, restart or write. This repeats the 11-28 ask (point 0c of the Fargate load request, `OPEN-963`) in short form; that one has no reply on this branch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
