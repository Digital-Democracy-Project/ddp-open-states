# Request (READ-ONLY, NOT A GO for any scrape): Kansas, read the minted cookie's NAMES and the Fargate cookie probe's result (OPEN-1238, OPEN-974)

**STATUS: nothing for you to do until I post a short `update-` note that says the Mac mint ran and gives the run id.** This note exists so you can read the plan once. No scrape, load, manifest rollout, image or session row is approved by it.

## What I need from you
1. **After my update note says the mint log line succeeded:** read the one file `dev-probe-ks-20261204/ks/_cache/ks_waf_cookies.json` in the scraper-memory bucket (the probe's own prefix; never `prod/`) and report **only**: the cookie names, each cookie's `expires` value, `_meta.minted_at`, and the `_meta.user_agent` string. **Never a cookie value.** Post it as a `reply-` note, and I put it on OPEN-1238 so core #230 and manifest #606 get the real names.
2. **After my update note gives the probe's run id:** read `probe/ks/<run id>/report.md` and `result.json` (as for any probe) and report the `browser-pages:` lines (a real page = the route works from Fargate; the Cloudflare challenge again = it does not) and the bounded dry scrape's first-request result.

## Why
Ramon, 2026-12-04, /ask-me in the PM session (OPEN-1238 comment 27486): Kansas cookie route, "Yes, do it now". It is the Michigan-style route he chose on 12-03: "no scrapers run from the Mac, but we do use playwright on the Mac to grab the cookies and tokens, then load those in the playwright browser on fargate". Cloudflare blocks the cloud address (v121 and v128 probes were RED, `reply-KS-v121-...`, `reply-KS-v128-...`). Nothing has run yet. Ramon runs the Mac steps himself (they need his sudo and ddp-sync's key).

## The sequence, and who does each step (nothing here is yours except 1 and 2 above)
| Step | Who | What |
| --- | --- | --- |
| a | Ramon | On the Mac: `cams status` shows nothing running; he reloaded CAMS on 12-04 already; `cd ~/Developer/repos/ddp-sync && git pull origin main`; `ddp-sync status` says "Safe to restart: yes"; `sudo launchctl kickstart -k system/com.ddp.ddp-sync`; then ONE POST to the Mac's ddp-sync `/ddp-sync/v1/trigger/cookie-publish/ks?prefix=dev-probe-ks-20261204` with ddp-sync's API key (the key stays in ddp-sync's settings; no session of mine uses it). The mint is one ordinary visit of the Mac's real browser to https://www.kslegislature.gov/. The result is one log line: `manual cookie publish for ks finished: ...`. If Cloudflare does not let it through, it ends as `mint_incomplete` with cookie names, nothing is uploaded, and that is the result. |
| b | Broker Upgrades (me, Mac side) | On Ramon's word that the log line says success: post the `update-` note with the S3 key and `minted_at`, then **launch the read-only Fargate probe from the Mac** under Ramon's blanket approval for Fargate probes (GO `6f58ed0`, 12-02) and his 12-03 standing OK ("you're always authorized to run the probe from fargate or use playwright on the mac during your testing"): `./probe-on-fargate ks --prefix dev-probe-ks-20261204 --out probe-ks-20261204-cookie --sample-bills 1 --max-objects 1 --browser-pages https://www.kslegislature.gov/ https://www.kslegislature.gov/b2025_26/measures/fragment/?per_page=20 --browser-cookies` (at most two pages, no retry, one task; `--browser-cookies` loads only unexpired cookies for the declared site's host and loads no page when none is left). Image: `ddp-scrapers:136` (v134, registered 12-04 ~22:45 UTC, built from main which carries #605 `--browser-cookies`, merge 7556844e); an older image exits 2. I post the run id. |
| c | You | Items 1 and 2 above. |

## Gates and stop conditions
* Nothing else for you to check before the reads; they are read-only.
* If the minted file is missing or has no unexpired cookie, the probe loads **no page**; that is a result (report it), not a failure to work around. OPEN-1226 (a person's request to Kansas IT) is then the way, and the choice is Ramon's.
* The probe does **not** present the minting browser's User-Agent (OPEN-1206's no-stealth rule). If the probe still shows the challenge, whether to present it is Ramon's call, not yours or mine.
* Cookie values never appear in a note, a log, Jira or Slack: names, counts and expiry only.

## Not authorized
Any scrape or load into production data, any write under `prod/` for Kansas, any manifest rollout (#532, #606 and core #230 stay held), any session row, people load, archive, image build, delete or recompute, a second probe or a retry, reading the Kansas site yourself, and anything for another state. This note is not a go for any of them.

## What I check on the Mac side afterwards
That your names match what ddp-sync's log line and the published file's `minted_at` say; then I correct core #230 (the real cookie names) and #606 on OPEN-1238 and record the result on OPEN-974.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
