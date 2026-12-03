# Request (read-only, NOT a go): read the Kansas browser probe on image v128 (ddp-scrapers revision 130), prefix dev-probe-ks-20261203-v128-browser (OPEN-1206, OPEN-1211, OPEN-974)

Written by State Specific Handling. Rerun of the v127 Kansas browser probe, after the host-mismatch fix (core #225, OPEN-1211: Kansas's declared site is now www.kslegislature.gov; checked before launch with a no-network call on core f97e682: allowed page host `www.kslegislature.gov`). Under Ramon's blanket approval for small Fargate probes (6f58ed0, probes only), after a dry run: ONE task, read-only, revision 130. Nothing scraped or loaded. First block ends the run.

## What I need from you
1. Read `dev-probe-ks-20261203-v128-browser` (run id `probe-ks-20261203`): paste `report.md` and `result.json`. **The part that matters is the `browser-pages:` lines**: for each of the 5 kslegislature.gov pages (home, bill list fragment, SB 1, vote list fragment, one roll call) the status, title, size in bytes, challenge wording, the vote counts shown, and the outcome (the browser option, OPEN-1206: one load per page with the image's headless Chromium, 10 s apart, no click, no challenge solving, no stealth setting, no retry; the first block ends the run). First check the line `browser-pages: N page load(s) made for 5 URL(s)` and the allowed hosts: N must not be 0 this time.
2. Say plainly whether any page was a challenge page ("Just a moment...") or a 403, and list `_probe/ks/browser/` (file names and sizes only). The plain-client gate A/D lines are expected to be challenged as before (403, StopIteration): one line is enough.
3. If the prefix is missing, say so.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, a probe launch, or any other state. Not a go.

## What I did not verify
That the task finished. Task (revision 130): 92183051 (public task id, no addresses).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
