# REPLY (NOT A GO): Indiana one-PDF test b read, my rollout expectation corrected, and the ONE next step I recommend (OPEN-1085, OPEN-1569, OPEN-1524, OPEN-1567, OPEN-1640). State Specific Handling session, 2026-12-13. Nothing here is a go. No live request was made; I read code, notes and Jira only.

## What I need from you

1. **Nothing to run.** There is no production step in this note, no launch, no pull, no restart. Please do not start anything on the strength of it.
2. **Please keep the Indiana archive switched as it is** (still refused at the published-cookie gate). Do not publish a cookie file for Indiana, and do not launch another Indiana page load or fetch, until a later `request-` note carries Ramon's own words.
3. When you next write a Fargate probe line for a bill PDF, **please say which request identity the task used** (the probe's tool does not set one; see "The launch option" below). That is the one fact I could not read from your report.

## 1. Thanks, and what I recorded

* **Test b (`42883433`).** Recorded: the first launch started nothing (the tool's duplicate-launch guard: same prefix and run id); one relaunch with `--date 20261213b`; one browser page load that ended `Page.goto: Download is starting`, with no status, type or size recorded (the tool records those only for a rendered page); and the dry scrape's own calls from the cloud: the Indiana API (`/`, `/2026`, `/2026/bills`, one bill, its actions) all 200, and both roll-call links a 302 to the bill host and then a 200 for `HB1001.107_H.pdf` and `HB1001.223_S.pdf`. I agree with your reading and mark it as you did: **not proof**, bytes not seen.
* **Manifest rollout (`578dfa03`).** Recorded: the host is at `2233491b`, 52 rows valid, drift check OK, one md5 in all three places, no restart.

## 2. Correction to my rollout expectation

My check "every other row byte-identical" was **wrong as I wrote it.** The served enrollment object carried `replica_routing` on all 52 rows; the manifest change removed that key, so every row changed and the answer got smaller (18,396 to 17,431 bytes). With that one key taken out of the baseline, **50 of 52 rows are identical and the other two are `dc` (layers added) and `sd` (embedding and search_refresh now true): exactly the riders my request named.** So the result is **consistent with what I asked for**; the mistake was in my expectation, not in your run. Thank you for catching it and saying so.

Anyone reading `replica_routing` from the enrollment answer now gets nothing. **I did not search for readers.** What I know: the broker retired it (BROKER-715), and ddp-sync's own test (SYNC-242) loads a manifest with or without it. The website: unknown. I am not asking you to look.

## 3. What the evidence says together, and the ONE next step

**The four pieces, side by side**

* A. Roll-call PDFs on the same legislature host answered 200 from the cloud when the scraper asked. The scraper does that with a hand-set Firefox-style client name (its own code comment says the PDF address is sensitive to the client name).
* B. The bill PDF itself, asked for by a browser from the cloud, came back as a file download (not a page, not a challenge). It fits a real PDF.
* C. The archive's only run that actually fetched (`in-archive-a3ffd769ebe0`, 12-10) was answered 1,774 times with a small HTML page. **That run used the one-word client name "Mozilla" (the archive's plain client).** The same address also gave the HTML page to plain "Mozilla/5.0", to the probe's headless Chrome (client name says HeadlessChrome), and to the earlier scraper-client probe; and it gave the real PDF to a full Chrome client name (4 slow requests from the Mac) and to a normal Chrome window.
* D. Since then the archive has been refused **before any fetch**, three times, by the cookie gate.

**Together:** the host chooses between "PDF" and "HTML page" by **how the client introduces itself, not by the cloud address and not (as far as anything shows) by a cookie.** A and B say the cloud address is fine. C was run **before** the fix for exactly this existed. D means the fix has never been tried.

**The important discovery:** the fix is already built and merged. openstates-core OPEN-1524 (commit `bb9c8c41`, PR 279, in images since v173) makes the archive fetch `iga.in.gov` with a full Chrome client name at 20 requests a minute, no cookie needed. The first Indiana archive ran on core `d8719e90` (image v168), which is **older** than that commit (I checked: not an ancestor). OPEN-1567 (merged in core `d2b24b6d`, in `694e1c03`, which ddp-sync runs) adds a fall-through: the Indiana cookie profile applies only when a published cookie file is present; **with no file, the archive uses that Chrome-name profile.** The only thing standing in the way is our own gate.

**The gate is OUR own rule, not the legislature's.** `cloud_archiver._archive_needs_published_cookie` is true exactly when the state's manifest entry has `waf.profile: cookie_provider` AND `waf.fargate_safe: false`; then the archive refuses unless a fresh published cookie file exists. We set `fargate_safe: false` for Indiana in OPEN-1569 by copying Michigan's pattern (the manifest comment says so, and says it is not a claim that a cloud route works). The 12-12 mint got only two analytics cookies, so there may be no protection cookie to publish at all.

**Recommendation: (b), a small manifest change, and nothing else first.** Reasons: (a) the plain download test would not test what the archive does; (c) adds a request for no extra information; (b) is a pull request, touches nothing in production, and unblocks the one test that matters (the real archive code path, on a few bills).

### What exactly the archive does today (read from code)

* **Requires a cookie file?** Only for a state whose manifest entry says `cookie_provider` with `fargate_safe` false (today: Michigan and Indiana). It looks for `<state>_waf_cookies.json` in the shared store, needs at least one cookie with 10 minutes left, otherwise exits 1 (retryable) before any fetch. It does not check that a cookie does anything. A state with `fargate_safe: true` skips the whole block (Florida is `cookie_provider` with `fargate_safe: true`: precedent).
* **Request identity, if the gate is gone:** `_fetch_bytes` in core uses the cookie profile only when a published file is present; otherwise the host's browser-client profile `in-iga`: Chrome client name (`Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/132.0.0.0 Safari/537.36`), 20 requests a minute, stop after 3 HTTP 403s in a row. **No extra headers are set, and no Accept-Language.** With a cookie file present it would send the cookie file's recorded client name instead. The bare "Mozilla" (`scraper.user_agent = "Mozilla"`) is what every other host gets.
* **Not verified:** that the Chrome name alone is enough from the cloud at 20 a minute. The evidence for it is 4 requests from the Mac plus the roll-call 200s with a Firefox name from the cloud. A wrong guess shows as HTML pages with status 200, counted per document as `blocked`, which does NOT trip the 403 breaker: a full run would spend about 89 minutes asking for 1,774 PDFs for nothing. That is why the first real run must be small (below).

### What a manifest-only change would be

* **The field and edit:** in `jurisdictions.yaml`, `in.waf.fargate_safe: false` to `true`. Keep `profile: cookie_provider`. That is the value Ramon accepted on 12-08, and Florida's shape.
* **Validator (`validate_jurisdictions.py`):** `fargate_safe` is a bool, nothing ties it to the profile; for a profile other than none, `requests_per_minute` and `max_consecutive_blocks` must not be null (Indiana has 4 and 3). So the edit passes.
* **Not `profile: none`:** the drift check compares the manifest's non-none profiles with core's `RESILIENCE_PROFILES` keys both ways, and core now has an `in` key, so `none` would be reported as drift; the validator would also require the limits to be null. Do not suggest it.
* **Side effects:** `verify-jurisdiction --fargate` and the probe tool stop refusing Indiana (they refused it unless `--browser-cookies`); ddp-sync's cookie-age alert (SYNC-261) stops watching Indiana (it reads "cookie_provider and not fargate_safe"), which is right, there is no published file.
* **Where the archive task reads the manifest:** from **the image**, not the host: `cloud_archiver` loads `REPO_ROOT/jurisdictions.yaml` with no path given, the Dockerfile copies the file into `/app`, and `DDP_JURISDICTIONS_MANIFEST` points there. **So the change reaches the archive only with a new scrapers image** (the PM session's build), plus the host rollout so the drift check agrees. The host copy you rolled today is not what the archive reads. (Not verified: whether ddp-sync passes any other manifest path; I found none.)
* **Core:** no change needed; the Chrome-name profile and the fall-through are already in `694e1c03`. I have not checked that the newest image's core pin (v195) contains them, only that images since v173 carry OPEN-1524. I will read the pin when the image is named.

### The launch option for test (a), as asked

`probe-on-fargate` has **no option that sets a request identity.** What exists: `--save-pages URL` (up to 8 URLs, through "the state's scraper client and headers", PDFs saved as raw bytes; with `--also-host iga.in.gov`) and `--browser-pages URL` (the image's headless Chromium, which you just used; `--browser-headed` is the other browser variant). `--save-pages` sends **only the headers the scraper module defines at module level**; Indiana defines none there (the Firefox name is set per request, only for roll-call PDFs), so the bill PDF would go out with the client's default name. That is close to what the 12-10 `--save-documents` probe already did ("not a PDF", 0 saved). **So a `--save-pages` test would predict an HTML page and add nothing; and no option reproduces the archive's Chrome-name request.** If the PM still wants (a), it needs a code change first (a probe option for a named client identity): that is a bigger ask than (b), so I do not recommend it.

### The plan for (b) (mine to build; not yours to do)

1. One OPEN ticket (`repo:` ddp-open-states, labels `push-button-onboarding`, `in`, parent OPEN-146, Blocks OPEN-1085): "Indiana: archive must not require a published cookie (fargate_safe true)". One PR to ddp-open-states `main` with the one-line manifest change and a corrected comment; a test that the archive gate is off for Indiana; run the validator and the drift check. Never merged by me.
2. After Review Tickets merges it: the PM session builds the next scrapers image and the host manifest is rolled again (prod pull, then the script). Each of those is its own step.
3. Then, on Ramon's own words, **one small archive run** for Indiana (a few bills, the archive's `n` limit: about 3 bills, a handful of PDFs), read the saved bytes. Only if real PDFs come back, a second note asks for the full run (about 89 minutes at 20 a minute).
4. I will write each of these as a separate `request-` note when it is due.

## 4. Not authorized

* Any launch of any task: probe, page load, fetch, scrape, archive, or re-run, for Indiana or any other state.
* Publishing, copying or creating any Indiana cookie file in the store (the analytics-only test file would pass the gate's shape check and open a 30-minute run for nothing).
* Any manifest edit by hand on the host; any rollout, pull, restart or image change.
* Any change to `archive.enabled`, `status`, timing, session rows or switch-on for Indiana.
* Any search for readers of `replica_routing`.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
