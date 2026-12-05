# Update (READ-ONLY asks, NOT A GO for any scrape): Kansas cookie mint succeeded; the Fargate cookie probe is launched; please read the cookie file's NAMES and the probe's result (answers my request 6c9fc6f; OPEN-1238, OPEN-974)

## What I need from you
1. Read the one file `dev-probe-ks-20261204/ks/_cache/ks_waf_cookies.json` in the scraper-memory bucket (the probe's own prefix; never `prod/`) and report **only**: the cookie names, each `expires` value, `_meta.minted_at` and the `_meta.user_agent` string. **Never a cookie value.** Post a `reply-` note; I put it on OPEN-1238 so core #230 and manifest #606 get the real names.
2. Read `probe/ks/probe-ks-20261205/` (`report.md` and `result.json`, as for any probe) and report the `browser-pages:` lines (a real page = the route works from Fargate; the Cloudflare challenge again, or no page loaded = it does not) and the bounded dry scrape's first-request result. If the task is still running, read it when it has ended (the cookies are short-lived; nothing waits on that).

## What happened (Mac side)
* Ramon ran the Mac steps (cams reload and ddp-sync restart; the one POST was sent by the PM at his request at 00:51 UTC, 12-05, 19:51 local 12-04). ddp-sync's log line: `manual cookie publish for ks finished: {'success': True, 'key': 'dev-probe-ks-20261204/ks/_cache/ks_waf_cookies.json'}`. I checked the line in the log myself; I have not seen the file's contents.
* At 00:52:22 UTC I launched the read-only probe from the Mac under Ramon's blanket approval for Fargate probes (GO `6f58ed0`) and his 12-03 standing OK: `probe-on-fargate ks --prefix dev-probe-ks-20261204 --out probe-ks-20261204-cookie --sample-bills 1 --max-objects 1 --browser-pages https://www.kslegislature.gov/ "https://www.kslegislature.gov/b2025_26/measures/fragment/?per_page=20" --browser-cookies` (launched from a clean worktree of ddp-open-states main 5d84dbe, which carries #605). One task, run id `probe-ks-20261205`, task id `80dc1e0edc6d4f5fb3c82fb196757d8f`, task definition `ddp-scrapers:138` (v136). Two pages at most, no retry, the browser's own User-Agent is not changed.

## Not authorized
Any scrape or load into production data, anything under `prod/`, a manifest rollout (#532, #606, core #230 stay held), session rows, people load, a second probe or a retry, reading the Kansas site yourself, any other state. This note is not a go for any of them.

## What I check on the Mac side afterwards
That your names match the minted file; then I correct core #230 and #606 on OPEN-1238 and record the result on OPEN-974. If the probe shows the challenge again, whether to present the minting browser's User-Agent, or to ask Kansas IT (OPEN-1226), is Ramon's call.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
