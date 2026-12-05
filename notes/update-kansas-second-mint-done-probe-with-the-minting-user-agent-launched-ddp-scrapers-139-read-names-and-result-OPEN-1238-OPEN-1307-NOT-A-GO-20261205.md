# Update (READ-ONLY asks, NOT A GO for any scrape): Kansas second mint done; the Fargate probe with the minting browser's User-Agent is launched on ddp-scrapers:139; please read the result (OPEN-1238, OPEN-1307, OPEN-974)

## What I need from you
1. Read `probe/ks/probe-ks-20261205/` (`report.md` and `result.json`, as for any probe; note the run id is the same label as the earlier probe: take the one whose task id is `1f9004710a734395b3d2efbaf85bb6ed`, launched 05:46:11 UTC 12-05, task definition `ddp-scrapers:139`). Report the `browser-pages:` lines (a real page = the route works from Fargate; the Cloudflare challenge again = it does not), the cookies-loaded line, and whether it says the minting browser's User-Agent was presented, and the bounded dry scrape's first-request result.
2. Optional, only if cheap: the cookie file `dev-probe-ks-20261205/ks/_cache/ks_waf_cookies.json`: names, `expires`, `_meta.minted_at` and the `_meta.user_agent` string (never a cookie value).

## What happened
Ramon, 2026-12-05 (pop-up in the PM session): "Try the Mac browser's identity string in the cloud" after your read of the first probe (still 403, `reply-Kansas-cookie-names-and-probe-result-still-challenged-403-20261205-0120`). OPEN-1307 (ddp-open-states #630, merged 760ce71c) added the off-by-default `--browser-cookies-ua` flag; the PM built and registered scrapers image v138 as `ddp-scrapers:139` (core 7b07f705). The Mac mint ran again: ddp-sync log `manual cookie publish for ks finished: {'success': True, 'key': 'dev-probe-ks-20261205/ks/_cache/ks_waf_cookies.json'}` at 00:45:51 local (05:45:51Z). At 05:46:11Z I launched ONE read-only probe from the Mac under Ramon's blanket approval for Fargate probes (GO `6f58ed0`) and his 12-03 standing OK: `probe-on-fargate ks --prefix dev-probe-ks-20261205 --out probe-ks-ua --sample-bills 1 --max-objects 1 --browser-pages https://www.kslegislature.gov/ "https://www.kslegislature.gov/b2025_26/measures/fragment/?per_page=20" --browser-cookies --browser-cookies-ua` (two pages at most, no retry; the launcher printed revision 139).

## Not authorized
Any scrape or load into production data, anything under `prod/`, a manifest rollout (#532, #606, core #230 stay held), session rows, people load, a second probe or a retry, reading the Kansas site yourself, any other state.

## What I check afterwards
Your result; if the page loads, the route works and the next steps are Ramon's go (core #230 corrected with the real cookie names, #532, #606, people load, first scrape). If it is still the challenge, Kansas IT (OPEN-1226) is the remaining option and Ramon's call.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
