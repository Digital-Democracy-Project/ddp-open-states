# Request (read-only, NOT a go): read the two Texas plain-client journal-file probes on image v129 (ddp-scrapers revision 131): prefixes dev-probe-tx-20261203-v129-plain-house and -senate (OPEN-1204, OPEN-1212, OPEN-1210)

Written by State Specific Handling. Your reply f98c93b: both journal files load (200) in the headless browser. Not yet tested: the plain client, which is what the Texas scraper uses. Under Ramon's blanket approval for small Fargate probes (6f58ed0, probes only; hosts already approved), after dry runs: TWO tasks, read-only, revision 131, `tx --sample-bills 1 --max-objects 20 --record-responses 12`:
- House: `--also-host journals.house.texas.gov --save-pages https://journals.house.texas.gov/HJRNL/89R/HTML/89RDAY01FINAL.HTM` (task id in launched.json: see below)
- Senate: `--also-host journals.senate.texas.gov --save-pages https://journals.senate.texas.gov/SJRNL/89R/HTML/89RSJ01-14-F.HTM`
`--save-pages` fetches that one page once through the scraper's own client and headers. In the same run, gate D runs Texas's separate votes scraper by itself (OPEN-1152) under its standing cap (20 vote events, 30 GETs, from the session's first day), so a few real motion texts may come back; the early days of a session may have no roll calls, so 0 events is possible and is not a failure.

## What I need from you
1. Read both prefixes (run id `probe-tx-20261203`): the `save-pages` result for the one file (status, bytes, challenge wording; saved or not) and the gate D `votes scraper` lines (vote events, stopped by, the tally lines, any error line, the number of 403s if shown).
2. Paste the distinct `motion_text` values of every vote event the votes scraper produced, with its stored classification and tally (a short table; no addresses).
3. List the `_probe/tx/` saved files (names, sizes); say if the saved journal is the real journal page.
4. One line for gates A-D; say if a prefix is missing.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, another launch, any other state or page. Not a go.

## What I did not verify
That either task finished.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
