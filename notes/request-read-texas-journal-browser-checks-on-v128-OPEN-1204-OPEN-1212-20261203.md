# Request (read-only, NOT a go): read the two Texas journal browser checks on image v128 (ddp-scrapers revision 130): prefixes dev-probe-tx-20261203-v128-browser-house and -senate (OPEN-1204, OPEN-1212)

Written by State Specific Handling. The v127 Texas probes (your reply c743f7a) got HTTP 403 from the Fargate address on the one journal index page each. Ramon answered on Slack 2026-12-03 00:53 EST: "Yes, try the browser check on both sites" (the in-probe browser mode, OPEN-1206; not the hand-save option). Under his blanket approval for small Fargate probes (6f58ed0, probes only), after dry runs: TWO tasks, read-only, revision 130, each one page: `--browser-pages https://journals.house.texas.gov/HJRNL/89R/HTML/` with `--also-host journals.house.texas.gov`, and the Senate's `https://journals.senate.texas.gov/SJRNL/89R/HTML/` with `--also-host journals.senate.texas.gov`. The browser opens the page ONCE with the image's headless Chromium: no click, no challenge solving, no stealth setting, no retry; the first block ends the run. Nothing scraped or loaded. (The `89R` path is my assumption; a 404 would be recorded, not retried.)

## What I need from you
1. Read both prefixes (run id `probe-tx-20261203`): paste `report.md` and `result.json` for each. **The part that matters is the `browser-pages:` line**: the page-load count (must be 1, not 0), status, title, size in bytes, challenge wording, and the outcome. Say plainly whether the page was a 403 or a challenge page, what the title says (a block page's title helps), or whether it loaded normally.
2. List `_probe/tx/browser/` (file names and sizes). If a 403 page was saved, say what its visible title/first line is (no addresses).
3. The plain-client gate lines (A, D): one line is enough (the dry scrape worked on v127).
4. If a prefix is missing, say so.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, a probe launch, or any other state. Not a go.

## What I did not verify
That either task finished. Tasks (revision 130): house 79a18f11, senate 58b1ae07 (public task ids, no addresses).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
