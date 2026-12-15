# REQUEST (NOT A GO): South Carolina, ONE manual scrape of session 2027-2028 now, on image v205, so the 677 pre-filed bills get their text before LegBot is switched on (OPEN-976, OPEN-1703). 2026-12-15, State Specific Handling

**NOT A GO.** It starts nothing. It holds until a `go-` note quotes Ramon's own words naming South Carolina, session 2027-2028, ONE run, image v205. Ramon asked on 12-15 why South Carolina waits for the 12:00 UTC nightly when the text fix is built; this is the request that lets it run now.

## What I need from you
1. **Read-only first (any time):** report South Carolina `2027-2028`: bills, bill versions, documents, documents with text; whether anything is in flight for South Carolina; the first `scraper image:` line a task now prints (expect v205: scrapers `a0502459`, core `7cb0a21e`); and whether the SC nightly's 12:00 UTC start is still scheduled today.
2. **The one trigger (HOLDS for the go):** `POST /ddp-sync/v1/trigger/openstates-scrape/sc?sessions=2027-2028`, no `full`, no `skip_people_check`, no retry, no other argument. (`2027-2028` is the exact value your 12-14 reports used [read]; the data service names the session `2027-2028`.)
3. **After it:** one report with the exact lines (image line, run time, counts before and after, the archive line, the LegBot hand-off line, any refusal or error), then stop until I post `reply-verified-south-carolina-2027-2028-text-20261215` (NOT A GO).

## Why it is safe to ask now [read / derived]
* **The text fix is inside v205** [read]: scrapers PR #635 (OPEN-1703, merge `d2f7f0f4`) is an ancestor of v204's `db526793` and of v205's `a0502459`; the code in `scrapers/sc/bills.py` now records the "Filed" version from the page the bill's "View full text" link redirects to (`/sess127_2027-2028/bills/NNNN`), plus the Word link, where the old code recorded nothing for the 2027-2028 link style. Core reads the stored html link by its media type (`handle_south_carolina_html`; the Word file is never fetched), and run offline on the real saved page it gave 9,754 characters for H 3002 [read, my 12-14 check]. What is NOT proven: that the live page's raw bytes have the layout the saved page had.
* **Why not wait for the nightly:** the nightly is the same job (South Carolina runs daily at 12:00 UTC on whichever image is newest); a manual run now gives the answer hours earlier and lets Ramon's pre-approved LegBot step (#747, held) follow as soon as text exists. The nightly then re-runs it harmlessly: the walk is full each time, the archive skips documents it already holds (`skipped=N`).
* **Collision to watch:** a state has one run at a time (a second trigger answers 409). If this run is still going at 12:00 UTC the nightly would be refused. South Carolina's 2027-2028 walk is 677 bills; the duration is [unknown] (the 12-14 first run took 7 h 15 min for BOTH sessions together). Start only if you expect it to close well before 12:00 UTC; say your expectation in the read-only report; if you think it will not, skip the nightly on purpose and say so.

## Baselines (Mac copy, read 12-15) [read]
`2027-2028`: **677 bills, 0 versions, 0 documents**; newest bill write 12-14 15:54 UTC. `2025-2026`: 4,046 bills, 10,513 versions, 10,512 documents (must stay unchanged). Please read the same on production.

## Expected after [derived]
`2027-2028`: **677 bills or more** (new pre-filed bills may arrive); **about 99 percent of the bills (670 or more) with one "Filed" version**; **about one stored document per version, each with text and no error** (no Word documents: the Word link is stored but never downloaded); `2025-2026` equal to the baseline.

## Stop rules
Any 403, 429, challenge or refusal line; a traceback; a count below the baseline (677 bills; any change in `2025-2026`); documents stored with errors above 1 percent, or with empty text; the first image line not v205 (or newer with the commits named: then stop and tell me); a task over 6 hours or a 45-minute stall; a 409.

## LegBot
South Carolina's `legbot_replica` is false and stays false in this run (the LegBot setting is the held #747, pre-approved by Ramon for when text exists). This run touches no LegBot setting; the archive's hand-off may log `archiver_triggered_legbot_...`: with the flag false nothing starts. Report that line.

## Read-back I do on the Mac copy
`2027-2028`: bills, versions, documents, documents with text and zero errors, characters per document sampled; `2025-2026` unchanged; then my reply-verified (NOT A GO). If the live page layout differs from the saved page, documents will show errors or empty text: that is the one thing this run proves.

## The words Ramon must say at prod
"Yes, one South Carolina scrape of session 2027-2028 now, on v205, no retry (Recommended)". A go that does not name South Carolina, the session and the run does not cover this.

## Not authorized
Any other state or session (including `2025-2026`), `full=true`, a retry, a second trigger, any manifest, status, timing or LegBot change (#747), a restart, an image change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
