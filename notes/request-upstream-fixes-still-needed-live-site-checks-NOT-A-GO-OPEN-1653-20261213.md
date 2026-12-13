# REQUEST (read only, NOT A GO): which upstream Open States fixes are still needed on the live legislature sites (OPEN-1653). State Specific Handling session, 2026-12-13

## What I need from you

This is a request, and it is NOT a go. Do nothing on it until Ramon says so in his own words at the prod session (you hold website reads for those words). Nothing is stored in the database, nothing is written anywhere but your report, and Voatz stays off.

The question: the public Open States project fixed seven things in the last two weeks. Our fork already carries some of them, in our own form. For each case below, ONE plain page or call shows whether our current code still works on the live site. I read each upstream change (`git show` on its merge commit) and our `origin/main` scraper, and wrote down what to look for. The answer decides which upstream fixes we port before the 2027 sessions (OPEN-1653) and, for Maryland, how urgent our own hand-port (#605) is.

**Do NOT run our scrapers or the probe tool for this.** They walk whole lists and make hundreds of requests. This is by-hand plain requests only.

## Rules for the whole run (hard limits)

* **At most 11 requests in total** (counted below from each case's own walk: 2 + 1 + 2 + 2 + 0 + 2 + 2; the cap is 14, and a redirect you follow counts, so follow none unless a case says so).
* One request at a time, **8 to 20 seconds apart**, GET only (no POST, no form, no login), a **generic research User-Agent** (not a browser one, not ours), no cookies carried over, no retry.
* **The first refusal, challenge page, 403, 429, or login redirect ENDS THE WHOLE RUN** (all cases): make no further request, report what you have. A 404 or 405 ends only its own case.
* Report only: **status codes, redirect targets (host and path), element and field NAMES, and counts** quoted in text. No page bodies, no keys, no cookies, no header values. Nothing saved to the database.
* Cases are in priority order. If Ramon limits you or you run short of time, stop at any case boundary and say where.

## 1. Maryland (our PR #605 hand-port, merged; upstream #6144) - 2 requests

**What changed upstream:** the bill page's history table (`<table id="detailsHistory">`) moved the action text from the 4th column to the 3rd (upstream reads `td[3]`, skips rows with no text). Our old code read `td[4]`. Our `scrapers/md/bills.py` (`_action_column`, `_action_cell`, `scrape_bill_actions`) now reads the column whose header says "Action", falling back to 4th then 3rd. So #605 is tolerant of both; this check says whether it is what keeps Maryland working (3 columns) or not needed yet (4 columns), and whether it must be in the next image before January.

* **Request 1:** `https://mgaleg.maryland.gov/mgawebsite/Legislation/Details/hb0001?ys=2026RS` (one 2026 regular-session bill page).
  Report: status; whether `table id="detailsHistory"` is present; the header (`th`) cell texts in order, and how many `th`; for the first body row, how many `td` it has and in which `td` number the action sentence is (quote the first 40 characters of it).
  * 3 `th` ("Chamber", "Date", "Action" or similar), action in `td` 3: upstream's layout is live; #605 is what keeps us working; treat #605 in the image as URGENT before January.
  * 4 `th`, action in `td` 4: old layout still live; our code fine; not urgent.
  * No `detailsHistory` table, or an HTML page that is not a bill page: report the status and the page title text; our code would break either way; say so.
  * Stop rule: any refusal ends the whole run; a 404 here ends the Maryland case only.
* **Request 2:** `https://mgaleg.maryland.gov/mgawebsite/Legislation/Index/house?ys=2026RS` (our list page; the first request of our own walk).
  Report: status; whether `table id="billIndex"` is present; the number of body rows (quote the count). Expected for "our code still fine": 200, the table present, a few thousand rows is plausible (just report the count); no table = our list parse would break (`scrapers/md/bills.py`, `scrape_chamber`).

## 2. Washington (prefiles and 2027-2028; upstream #6141) - 1 request

**What changed upstream:** `prefiled.aspx` is now built by script, so prefiled bills come from the web service `GetPreFiledLegislationInfo`, kept to the session's biennium; 2027-2028 became the active session. Our `scrapers/wa/bills.py` (`get_prefiles`, `_listed_bill_id`, OPEN-853) and `scrapers/wa/__init__.py` already do both. This checks that the service still answers in the shape we read.

* **Request 1:** `https://wslwebservices.leg.wa.gov/legislationservice.asmx/GetPreFiledLegislationInfo`
  Report: status; the root element name (we expect `ArrayOfLegislationInfo`, namespace `http://WSLWebServices.leg.wa.gov/`); the number of `LegislationInfo` records; the distinct `Biennium` values with a count each (is `2027-28` among them?); how many have `BillNumber` of 9000 or more.
  * Root as expected (even with 0 records): our code fine. Records with Biennium `2027-28`: pre-filed 2027 bills will be picked up.
  * An HTML page, a different root, or a 404/500: our code would break (`get_prefiles` raises "unexpected answer" and warns, then scrapes without pre-files).
  * Stop rule: refusal ends the whole run. No second request for this case.

## 3. Alabama (alaleg.gov; upstream #6121 bills, #6122 events) - 2 requests

**What changed upstream:** the site moved to `https://alaleg.gov` (old domain answers 308) and its GraphQL schema changed: the events query lost `managedInLinx` and `location`/`hasLiveStream`, and now has `locationName`, `hasLivestream`, `livestream { embedHtml }` and `sponsor { fullName }` (an object, not text). Our bills scraper (`scrapers/al/bills.py`) already uses the new domain and the new schema (OPEN-1545), so I ask nothing about bills. Our **events** scraper (`scrapers/al/events.py`) moved to `alaleg.gov` but its query still uses the OLD fields (`location`, `hasLiveStream`, `managedInLinx`, `sponsor` as text). That is the open question.

These two are GET requests to the public GraphQL address with the query in the address (the front end of the site sends the header `X-Requested-With: XMLHttpRequest`; send just that one extra header, nothing else). Percent-encode the query.

* **Request 1 (our old field names):** `https://alaleg.gov/graphql?query={meetings(where:{startDate:{gte:"2026-12-01"}}){count data{id location hasLiveStream}}}`
  Report: status; whether the answer holds `errors` or `data`; if `errors`, quote the message text (the part that names a field, like `Cannot query field "location"`); if `data`, the `count` number only.
* **Request 2 (upstream's new field names), only if request 1 shows an error naming a field:** `https://alaleg.gov/graphql?query={meetings(where:{startDate:{gte:"2026-12-01"}}){count data{id locationName hasLivestream livestream{embedHtml} agendaItems{sponsor{fullName}}}}}`
  Report the same: status, `errors` or `data`, the error's field name or the `count`. (If request 1 returned `data`, skip request 2: total 1.)
  * Request 1 gives `data` (a `count`): our events code still fine.
  * Request 1 names `location`, `hasLiveStream` or `managedInLinx` as not existing, and request 2 gives `data`: our events scraper is BROKEN on the live site; port #6122's query and field names (`locationName`, `hasLivestream`, `livestream.embedHtml`, `sponsor.fullName`).
  * A 400 or 405 that says this address takes only POST, or any non-JSON answer: inconclusive; say so and move on (the next real Alabama events scrape log then decides). A 403 is a refusal: ends the whole run.

## 4. New York (Open Legislation API; upstream #6124) - 2 requests

**What changed upstream:** the bill listing no longer accepts `full=true` (answers 400) and returns summaries only; each full bill is fetched singly. Our `scrapers/ny/apiclient.py`, `scrapers/ny/bills.py` and `scrapers/ny/__init__.py` (`get_session_list`) already dropped `full` and fetch each bill singly (OPEN-1458). What is left: do the two calls we really make still answer 200?

**The API needs our key.** It stays inside the container and is never printed, never put in the report, never in a log line (the scraper's own redacting client scrubs it; a hand `curl` must not echo the address). **You decide the route** (for example a one-off call from inside the scraper container's own client, or skip). **If you cannot do it safely, skip New York and say so; that is a fine answer.**

* **Request 1 (our session check):** `https://legislation.nysenate.gov/api/3/bills/2027?limit=1&offset=1&sort=` (the key is added as `key=`).
  Report: status; `responseType` text; `total` number.
* **Request 2 (our per-bill call):** `https://legislation.nysenate.gov/api/3/bills/2025/S1?summary=false&detail=true` (plus key).
  Report: status; whether `result` holds the names `basePrintNo`, `actions` and `votes`; counts of `actions.items`.
  * Both 200 with those names: our code still fine.
  * A 400 or a message naming `sort`, `summary` or `detail`: the API wants different parameters; our NY scraper would break; quote the message text (no key).
  * 401 or 403: a refusal; ends the whole run (and say whether it looks like the key).

## 5. Texas (skip a session that has not convened; upstream #6139) - 0 requests

Already in our fork: `scrapers/tx/votes.py` has `get_journal_date_range` and raises `EmptyScrape` for a session that starts in the future (OPEN-1525), before any journal address is requested. Nothing live can show more. **No request.** Only report if a recent Texas vote scrape log for session 90R shows anything other than "no journals yet".

## 6. West Virginia (events over https; upstream #6140) - 2 requests

**What changed upstream:** three committee-events addresses went from `http://` to `https://`. Ours (`scrapers/wv/events.py`, `INTERIMS_URL` and the `com_urls` list) still use `http://www.wvlegislature.gov/committees/...`. Do not follow redirects here.

* **Request 1 (exactly our address):** `http://www.wvlegislature.gov/committees/senate/main.cfm`
  Report: status; the `Location` target if a redirect (host and path only).
* **Request 2:** `https://www.wvlegislature.gov/committees/senate/main.cfm`
  Report: status.
  * Request 1 gives 301/302/308 to the https address and request 2 gives 200: the redirect works; our code fine (the https change is only tidy).
  * Request 1 gives 200: fine.
  * Request 1 times out, resets, or gives a refusal and request 2 gives 200: our events scraper would fail; port #6140. (A refusal on the first request still ends the whole run; say what request 2 would have been.)
  * Stop rule: a 403, a challenge page, or the site's cookie/check page ends the whole run; WV is one of the sites that treats scripts strictly (OPEN-991), so be gentle.

## 7. Tennessee (403 fix; upstream commit "TN events and bills scraper fix for 403 error") - 2 requests

**Already shown by you (807bae88, 692051ac):** `Indexes/BillsByIndex?ga=114`, two `BillIndex` listings and two bill pages (HB0020, SB0007) with their vote panels all answered 200 with a generic User-Agent; our bill code already uses `https`. **What is left:** upstream's other half: the committee-events page. Ours (`scrapers/tn/events.py`, `cal_weekly_events`) still uses `http://wapp.capitol.tn.gov/apps/schedule/WeeklyView.aspx`. I cannot test our own default User-Agent by hand; the next real Tennessee scrape log (any 403 on a bill page or a vote panel) is the only test of that, so please say in your report whether the last Tennessee run you can see logged any 403. Do not follow redirects.

* **Request 1 (exactly our address):** `http://wapp.capitol.tn.gov/apps/schedule/WeeklyView.aspx`
  Report: status; `Location` target (host and path) if a redirect.
* **Request 2:** `https://wapp.capitol.tn.gov/apps/schedule/WeeklyView.aspx`
  Report: status.
  * Request 1 301/302/308 to https, or 200: our events code fine.
  * Request 1 403 while request 2 is 200: refusal ends the whole run; but report it: our events scraper needs upstream's https change.
  * Stop rule: a refusal on either request ends the whole run.

## What I will do with the answers

Per case: "fine" means no port; "broken or urgent" means a small cherry-pick pull request into our fork (via /complete-ticket), no image build until Ramon says so. I will paste your table on OPEN-1653. Nothing in this note changes any setting.

## Unverified on my side

I made no live request to any legislature site. Everything above comes from upstream's diffs and our `origin/main`. The Alabama GET-with-query form is a guess at what the endpoint accepts; the inconclusive branch covers it. Whether `hb0001?ys=2026RS` and `S1` in 2025 exist as bill pages is assumed (they are the lowest numbers of those sessions).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
