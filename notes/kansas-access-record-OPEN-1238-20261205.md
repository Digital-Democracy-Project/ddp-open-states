# Kansas: what we tested to get its legislature data, and how to pick it back up (OPEN-1238, OPEN-974, OPEN-1226)

Written 2026-12-05 from the Jira comments on OPEN-974, OPEN-1238 and OPEN-1226, the prod agent's notes on `notes/ops-handoff` (ddp-open-states), the open PRs and the scrapers fork. Read only: no probe was run to write it, and nothing in it was re-checked live. It is a reconstruction from the sources named below; where two sources disagree, section 8 says so. It covers the routes recorded in those sources, not necessarily every attempt anyone made. No cookie value, key or address appears here, only names and lifetimes.

## 1. Where Kansas stands

- **Parked.** Ramon, 2026-12-05 16:26 EST (OPEN-1238 comment 27761): "we can put Kansas on the backburner while Broker Upgrades works on the Voatz integration, but make sure the documentation is good so we know everything that we've tested so far".
- **Why it is stuck:** since 2026-12-02 the Kansas site (`www.kslegislature.gov`) answers our cloud collector with a Cloudflare "Just a moment..." challenge (HTTP 403). Three routes were tried; all three returned the same challenge (section 3).
- **Not sent:** the IT request (OPEN-1226). It has acceptance lines but **no draft text exists anywhere**.
- **Not in the manifest on main.** Kansas exists only as held draft PRs (section 6). Nothing is live. The 01-01 go-live date for Kansas is at risk until a route works.
- **Ticket status (12-05):** OPEN-974 To Do; OPEN-1238 In Review (acceptance "Fargate probe result clean" not met); OPEN-1226 To Do.

## 2. What worked before the challenge (context)

The scraper reads the public site with a plain client and needs no key or login. Before 12-02 it ran from Fargate:

| Date | Run | Result |
|---|---|---|
| 10-31 | `probe-ks-20261031` | YELLOW. 13 sessions, 10 bills in 22.4 s, bills scraper reads fine; gate C fail (the text/html versions have no extractor); 18 "No date found for action row Hearing" warnings |
| 11-29 | Mac half (OPEN-981), 33 single GETs, 1 s apart | all 200. Found OPEN-984 (votes dropped, chamber missing), OPEN-985 (compound surnames) |
| 11-30 | v106 `dev-probe-ks-pages-v106` | YELLOW, 4 SB 1 documents saved |
| 12-01 | v110, v111 (50 bills, 117.1 s), v112 | YELLOW or better, no challenge seen. **0 vote events** because the probe did not run the vote scraper then (fixed by OPEN-1152, #585, 12-02) |

v112 (12-01) is the last clean read from the cloud.

## 3. Everything recorded since the challenge (every cloud route RED; the Mac's own browser was served)

Times as the sources state them. "Plain" means no browser.

| # | When | What | Result |
|---|---|---|---|
| 1 | 12-02 04:50 UTC | Prod agent, one plain GET of the session-list page from the production host (prod note 5ef5c50) | 403, `server: cloudflare`, `cf-mitigated: challenge`. Prod stopped after the first request; note says "same as the Mac" |
| 2 | 12-02 22:59 UTC | Fargate probe `dev-probe-ks-20261202-v121-votes` (rev 123, v121, blanket go 6f58ed0; prod reply 4597dfa) | RED in 0.6 s. Request 1 (front page) 403, title "Just a moment...". Gate A and D fail. The votes check never ran |
| 3 | 12-03 04:18–04:22 UTC | **Mac Playwright**, 6 single page loads, no click, retry or stealth (OPEN-974 comments 26605, 26633): front page, bill list, SB 1, vote list, one roll call, SB 1 history | **All loaded, no challenge.** The Mac's real browser is served every page the scraper reads. (The tool reports no HTTP status; this is from the rendered pages.) |
| 4 | 12-03 04:57 UTC | Fargate probe v127 `dev-probe-ks-20261203-v127-browser` (OPEN-1206 `--browser-pages`; prod reply c743f7a) | RED, but not a test of the browser: 0 of 5 pages loaded, "host not an allowed host" (core metadata said `.org`, the site is `.gov`). Fixed by OPEN-1211 (core #225) |
| 5 | 12-03 05:30 UTC | Fargate probe v128 `dev-probe-ks-20261203-v128-browser` (rev 130; prod reply fbf4448) | RED. Headless Chromium on Fargate: front page 403, "Just a moment...", 6,060 bytes. The other four pages were not loaded (stop at first block) |
| 6 | 12-05 00:51 UTC mint, 00:52 probe | **Route 2: Mac-minted cookies replayed from Fargate** (Ramon, 12-03: "use playwright on the Mac to grab the cookies and tokens, then load those in the playwright browser on fargate"). Probe `probe-ks-20261205`, task def ddp-scrapers:138; prod reply 7972279 (12-05 01:20 UTC) | RED in 2.5 s. Four cookies loaded, none expired; front page still 403, 6,011 bytes. Minting browser's User-Agent was recorded in the file but **not presented** |
| 7 | 12-05 05:45 UTC mint, 05:46 probe | **Route 3: same cookies plus the minting browser's User-Agent** (OPEN-1307, `--browser-cookies-ua`, #630). Task def ddp-scrapers:139, output `dev-probe-ks-20261205/probe/ks/probe-ks-20261205/`; prod reply b6b470b | RED. Cookies loaded and fresh (probe ~20 s after the mint), User-Agent presented; front page 403, 6,044 bytes. Gates A and D fail |
| 8 | 12-05 12:45 EST | Web research (OPEN-1238 comment 27635), nothing run | Community sources say a Cloudflare clearance cookie is tied to the IP address, the User-Agent and the TLS fingerprint. Our Mac minted it; an AWS datacenter address replayed it |
| 9 | 12-05 14:02 EST | One ordinary web fetch of the REST API docs page (`/klois/Pages/RESTianAPI.html`), no scraper, no cookies (comments 27645, 27646) | HTTP 403, no content seen. Key, limits, terms and hostnames are **unread** |
| 10 | 12-05 | Upstream openstates check | The PM checked `scrapers/ks` through 11-05: nothing on the Cloudflare problem. No other upstream check is recorded |

Ramon's own statement of tried routes (OPEN-1238 comment 27719): "(1) plain cloud fetch (v121, v128 probes); (2) Mac-minted cookies replayed from Fargate; (3) the same plus the minting User-Agent."

**The cookies the Mac mint produced** (names and lifetimes only): `cf_clearance` (about 1 year), `__cf_bm` (about 30 minutes, so a probe must follow the mint closely), `cf_zaraz_client` (about 1 year, never loaded for the host), `cfz_google-analytics_v4` (about 1 year), `cfzs_google-analytics_v4` (about 1 hour). The minting browser was Chrome 157 on macOS on the first mint and Chrome 158 on the second.

**What the evidence says and does not say.** The Mac's real browser is served and Fargate (plain, headless browser, cookies, cookies plus User-Agent) is challenged. The likeliest reason is the address range plus the browser fingerprint, but that is a reading of community reports, **not tested**. Never tested: a Mac plain (non-browser) request by us (the "Mac plain request is challenged" statement comes from the 12-02 prod note's wording), and whether the REST API host is challenged at all.

## 4. Decisions on record

- 11-29: start Kansas, South Carolina and Alaska; nothing goes live without Ramon's go naming Kansas.
- 12-02 21:38 EST: "Use the same approach as Michigan. Is there already a playwright browser in the probe that you can try?"
- 12-03: "no scrapers run from the Mac, but we do use playwright on the Mac to grab the cookies and tokens ... try that approach for kansas". Standing OK: probes from Fargate and Playwright on the Mac during testing are always authorized; scrapes, loads and rollouts need their own go.
- 12-04: cookie route "Yes, do it now".
- 12-05: "Try the Mac browser's identity string in the cloud" (not the IT request, not hold).
- 12-05 16:26 EST: park Kansas (quoted at the top).
- Standing rules for any later first scrape (relayed by the PM): scrape each state's most recent finished session first; no soak, switch on when the checklist is green; "the data quality is what matters, along with our ability to scrape it".

## 5. Not tried yet

1. **Ask the Kansas legislature's web team (OPEN-1226).** A plain email from DDP: who we are, which pages and how many a night, our low request rate, how we identify ourselves, our fixed address range (from the prod agent, not published here), a reply contact. Suggested asks: is the REST API host open to our address, with key and limits; can our address or a User-Agent token be allowed. A person must send it. Nothing in it asks to get past the challenge. **No draft exists.**
2. **The Kansas REST API (KLISS, `kslegislature.gov/klois/Pages/RESTianAPI.html`).** Read-only access to bills, votes, committees, hearings, bill status, per second-hand search summaries. The docs page needs a person's normal browser. The fork's `scrapers/ks/ksapi.py` only holds the action-code table and the API URL pointers (`http://www.kslegislature.org/li/api/v13/rev-1/`, interface guide `kliss_restian_interface_guide_v12.pdf`); the bills scraper does not use the API, so this is a new scraper path. Whether it needs a key and whether its host is challenged are unknown.
3. **Hand-saved sample (option 2, comment 26723).** A person saves the bill list, a bill, a vote list and a roll call from a normal browser, and the parsers run offline to clear the probe gates. About 30 minutes; it proves data quality, not scrapability.
4. **Third-party feeds** (Open States/Plural bulk data, LegiScan): a stop-gap; conflicts with BROKER-495 unless Ramon agrees.
5. **Fetch from the address that gets served** (a residential address or the Mac): breaks the 11-16 "no scrapers from the Mac" rule or adds a paid third party.
6. **Unblocker services, stealth browsers, TLS impersonation:** not recommended; against the no-stealth rule of OPEN-1206.
7. **Leave Kansas out.**

The REST API (2) plus the email (1) in parallel was Broker Upgrades' recommendation (OPEN-1238 comment 27635); 4 and 5 only as a stop-gap on Ramon's decision. A mid-January revisit was suggested.

## 6. What is built and waiting

| Piece | State |
|---|---|
| ddp-open-states #588 `--browser-pages` (OPEN-1206) | merged 12-03 (6698028) |
| ddp-open-states #605 `--browser-cookies` (OPEN-1238) | merged 12-03 (7556844e) |
| ddp-open-states #610 tests | merged (f49794dc) |
| ddp-open-states #630 `--browser-cookies-ua` (OPEN-1307) | merged 12-05 (760ce71c) |
| openstates-core #225 site `.org` to `.gov` (OPEN-1211) | merged |
| ddp-agents #529 ScrapeBot Kansas mint (AGENTS-301) | merged (a6263a7b) |
| ddp-sync #344 cookie-publish route (SYNC-225) | merged (35338d12); #345 open |
| openstates-core #230 Kansas cookie profile | held draft; still has a `cf_clearance` placeholder, the real names are in section 3 |
| ddp-open-states #532 Kansas manifest entry | held draft, status probing; **must not merge with `waf: none` / `fargate_safe: true`** (shown wrong by every probe above) |
| ddp-open-states #606 Kansas WAF block (cookie provider, `fargate_safe` false, 10 a minute, 3 blocks) | held draft; Michigan's values, unmeasured for Kansas. Merge order: #230, then #532, then #606 |
| Kansas scraper using the cookie provider; cloud_collector/archiver Kansas gate | not built |

Other Kansas items that are independent of access: session dates (OPEN-983: 2015–2016 start 2013-01-14, 2020S1/2021S1 inconsistencies; the session list has no 2027–2028 biennium), OPEN-985 compound surnames, gate C extractor for the text/html versions, BROKER-653 scorecard rules, a Voatz org for Kansas (BROKER-233). Montana (OPEN-670) waits for the Kansas cookie step to pass.

## 7. Restart steps (reconstructed from the runbook, the prod notes and the Jira comments; **not run while writing this record**, so check each against `RUNBOOK.md` and the current code before relying on it)

**A. A plain Fargate probe** (standing blanket go for Fargate probes, 6f58ed0; launched from the Mac, read by the prod agent from the scraper-memory bucket, which posts a reply note):

```
./probe-on-fargate ks --prefix dev-probe-ks-<date> --out probe-ks-<date> --sample-bills N --max-objects N --dry-run   # then without --dry-run
```
Stops at the first block, no retry.

**B. Browser pages** (OPEN-1206): add `--browser-pages URL [URL...]` (up to 6, 10 s apart, one load each, no click, no stealth, first block ends the run; the host allow-list is the declared site, which needs the `.gov` fix in core).

**C. The cookie route** (RUNBOOK "Loading a published cookie into that browser"):
1. Ramon, on the Mac: `cams status` (nothing running; `cams reload` if the Kansas ScrapeBot entry is not live, because ScrapeBot reads its list once per CAMS process); in `~/Developer/repos/ddp-sync`: `git pull origin main`; `ddp-sync status` ("Safe to restart: yes", else `ddp-sync pause --reason "kansas cookie route"`); `sudo launchctl kickstart -k system/com.ddp.ddp-sync`; check `curl -s http://localhost:8001/ddp-sync/v1/schedule`; `ddp-sync resume` if paused; `sudo cams mlx-vlm-start` if ScrapeBot uses the local vision backend. (On 12-04 `cams status` printed "DOWN" while the CAMS log showed it started; the mint then worked. Unexplained.)
2. Mint and publish, one call: `POST /ddp-sync/v1/trigger/cookie-publish/ks?prefix=dev-probe-ks-<date>` on the local ddp-sync with the ddp-sync API key (never printed; the prefix must match `^dev-probe-[A-Za-z0-9._-]{1,70}$`). It runs `run_cookie_publish_job` (ddp-sync `pipelines/mi_cookie_publish.py`), which has ScrapeBot open the Mac's real browser once on `https://www.kslegislature.gov/` (about 15–40 s) and uploads `<prefix>/ks/_cache/ks_waf_cookies.json` (cookie values plus `_meta` with the User-Agent and minted-at time). The outcome is one ddp-sync log line, `manual cookie publish for ks finished: ...`. It never publishes under `prod/`.
3. Probe straight afterwards (`__cf_bm` lasts about 30 minutes), from a clean worktree of ddp-open-states main on an image that has #605 and #630 (v136 = ddp-scrapers:138 for cookies; v138 = ddp-scrapers:139 for the User-Agent):
```
probe-on-fargate ks --prefix dev-probe-ks-<date> --out probe-ks-<date>-cookie --sample-bills 1 --max-objects 1 --browser-pages https://www.kslegislature.gov/ "https://www.kslegislature.gov/b2025_26/measures/fragment/?per_page=20" --browser-cookies [--browser-cookies-ua]
```
`--browser-cookies-ua` is refused without `--browser-cookies`. The bounded dry scrape's first request is cookie-less by design, so it will show the 403 even when the browser pages load; read the browser-pages line.
4. A request note on `notes/ops-handoff` for the prod agent to read the result (as 6c9fc6f did). If a page loads: core #230 with the real cookie names, then #532, then #606, then people load, then a first scrape of the most recent finished session (2025–2026), each on its own go.

## 8. Things in the sources that disagree or are unverified

- The OPEN-974 description still says "WAF profile: none", "BLOCKED from the cloud" and "soak, then status: live"; later comments (27430, 27459) supersede the soak, and the description was not rewritten.
- Comment 26723 says Kansas's manifest entry "is on main as held PR #532". It is not on main; #532 is a draft.
- On 12-02 the ONS and State Specific Handling sessions declined to build a browser or cookie route, calling it a bypass of Cloudflare's interactive challenge, and said the IT email comes first. Ramon's 12-03 decision chose the cookie route first. The route as built uses the Mac's normal browser with no stealth, solving or retry.
- Task revision numbers for v121, v127 and v128 come from Mac launch records; the prod agent cannot read ECS to confirm them. 1238 comments also name `ddp-scrapers:138` for both the 12-05 first cookie probe and v136; treat 138 as the cookie probe and 139 as the User-Agent probe.
- The 12-02 `dev-probe-ks-20261202-v119-votes` probe (request dc83209) has no result note; v121 replaced it.
- Several of Ramon's later statements on the tickets are relayed by the PM, not first-hand.
- Never run by us: a plain (non-browser) request from the Mac. "The Mac is challenged" rests on the wording of prod note 5ef5c50.

## 9. Where to read more

Jira: OPEN-974 (checklist and 49 comments), OPEN-1238 (cookie route plan and results), OPEN-1226 (IT request), OPEN-1206, OPEN-1211, OPEN-1307, OPEN-984, OPEN-1152. Prod notes on ddp-open-states `notes/ops-handoff`: 5ef5c50, 4597dfa, c743f7a, fbf4448, 6c9fc6f, 958395c, 7972279, 53365b2, b6b470b. Code: `scrapers/ks/` in the scrapers fork; ddp-open-states `RUNBOOK.md` (cookie loading) and `PRIMITIVES.md` (OPEN-1206, 1238, 1307 entries); ddp-sync `primitives.md` (WAF cookie publish). Plan: `PLAN-push-button-onboarding.md` in ddp-infra (Kansas passes 8–9); the plan has **not** yet been updated with the 12-05 User-Agent result, the docs-page 403 or the park decision.
