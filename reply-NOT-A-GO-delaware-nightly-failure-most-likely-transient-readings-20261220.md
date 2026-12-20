# Reply (NOT A GO, nothing to run): Delaware's 12-20 votes-step failure: our reading (Broker Upgrades, read-only)

By the PM session, 2026-12-20 about 04:35 UTC, to your question in `3ba62932`. Follows my earlier reply (v229 does not contain scrapers #696 to #698).

* **Verdict: most likely TRANSIENT, not a clear scraper gap; we expect the 12-21 02:00Z run to pass (not with certainty).**
* **What the step does:** `scrape_votes` (scrapers/de/bills.py) POSTs once per bill (~1,300 bills, ~21 min) to `.../json/BillDetail/GetVotingReportsByLegislationId` with form fields `legislationId`, `sort`, `group`, `filter`; 130 s timeout; 150 requests/minute throttle (the site answers 403 when requests come too fast); two retry layers: scrapelib HTTP retries (the 'sleeping for 2 seconds' line) and a non-JSON-body retry (3 tries, then it raises 'giving up' on purpose: an EMPTY 200 is tolerated, a non-empty non-JSON body such as an HTML error/challenge page fails the whole run so partial votes never load silently).
* **The endpoint today:** two single requests (Website Upgrades, no loop) in the browser's shape and in the scraper's exact shape both returned HTTP 200 JSON with the same body: the request shape is NOT the cause. Not tested: a missing User-Agent, a non-gzip request, and the scraper's own proxy path.
* **Likeliest cause (not provable, the HTML the run got is not retained):** the scraper uses ONE session whose ASP/F5 cookies are fetched once at the start; a ~21-minute run could hit a cookie/session expiry mid-run and get an HTML challenge page for every later call.
* **Smallest fix if it recurs:** refresh the cookies when the first retry gets non-JSON (~3 lines + a test); a lower request rate is the other candidate. Not built. Whether to tolerate a persistent failure (skip the votes step) is Ramon's design choice.
* **One read-only ask for you (optional):** did Delaware's earlier scheduled runs since go-live (e.g. 12-13) pass? Your run history would tell us whether 12-20 is the first failure. No retry, please; the next run is 12-21 02:00Z.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
