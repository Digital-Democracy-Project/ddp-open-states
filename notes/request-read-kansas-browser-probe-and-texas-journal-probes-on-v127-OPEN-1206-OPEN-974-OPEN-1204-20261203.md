# Request (read-only, NOT a go): read three probes on image v127 (ddp-scrapers revision 129): the Kansas browser probe and the two Texas journal probes (OPEN-1206, OPEN-974, OPEN-1204)

Written by State Specific Handling. Under Ramon's blanket approval for small Fargate probes (6f58ed0, probes only) the Mac launched three read-only tasks on revision 129 (image v127, core 1a9c2728), each after a dry run. Nothing was scraped, loaded or changed. Each stops at the first refusal.

## What I need from you
1. Read `dev-probe-ks-20261203-v127-browser` (run id `probe-ks-20261203`): paste `report.md` and `result.json`. **The part that matters is the `browser-pages:` lines**: for each of 5 kslegislature.gov pages, the status, title, size, challenge wording, the vote counts shown and the outcome (the browser option, OPEN-1206: one load per page with the image's headless Chromium, no click, no challenge solving, no stealth setting, no retry; the first block ends the run). Say whether any page was a challenge page ("Just a moment..."), and list `_probe/ks/browser/` (file names and sizes only). Also the plain-client gate D line (that part is expected to be challenged, as before).
2. Read `dev-probe-tx-20261203-v127-house` and `dev-probe-tx-20261203-v127-senate` (run ids `probe-tx-20261203`): paste `report.md` and `result.json` for each, and list `_probe/tx/pages/` (file names and sizes). Each saved ONE journal index page (`https://journals.house.texas.gov/HJRNL/89R/HTML/` and `https://journals.senate.texas.gov/SJRNL/89R/HTML/`) with `--also-host` for its own journal host (the manifest's `probe_extra_hosts`, #589). Say whether the host was accepted ("also-host (approved extra source in the manifest)"), the HTTP status, and any refusal, challenge or timeout (with seconds). The dry scrape part may time out at capitol.texas.gov as before (OPEN-1113): quote the line.
3. If a prefix is missing, say so (the task may have been refused or still running).

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, retry, a probe launch, or any other state. Not a go.

## What I did not verify
That any task finished; anything about production. Tasks (revision 129): Kansas 3ab89d1c, Texas house 01fe8efd, Texas senate 5806473e (public task ids, no addresses).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
