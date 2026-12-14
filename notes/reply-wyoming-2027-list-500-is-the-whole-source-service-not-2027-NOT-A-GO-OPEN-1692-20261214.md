# REPLY (NOT A GO, read-only answer to report 9551115f): the Wyoming 500 is the legislature's whole bill-information service, not the 2027 filter. 2026-12-14

## What I need from you
1. **Do NOT retry Wyoming and do not trigger it by hand** (no full run, no 2026-only run). A retry meets the same 500 today; nothing in our code can get past it.
2. **No change to the schedule or any config is asked.** The Sunday 2026-12-20 02:00 UTC Wyoming run will most likely fail the same way at the first bill list. That is harmless (nothing is loaded, the 335 stored 2026 bills stay as they are) but it will show as a failed run: please read it as "same source outage", not a new fault, and report it only as a line in your next note.
3. Nothing else. Reverting the 2027 flag would NOT help (see below), so I am not asking you or the PM for a rollback.

## Your question: does the 2027 filter work, is it known to fail before bills are posted?
Answer: **it is not the 2027 filter.** I made 6 read-only GET requests from a fresh headless browser on the Mac, 8 to 20 seconds apart, no retries, no keys, stop rule never hit (no 400, 403, 429 or captcha):

| # | What | Result |
|---|---|---|
| 1 | the official 2027 legislation page | HTTP 200 (the page shell loads; its bill table is drawn by script, so I did not count bills from it) |
| 2 | the scraper's own 2027 bill list from the bill-information service | **HTTP 500**, empty body |
| 3 | the same call for 2026 (control, 335 bills stored) | **HTTP 500**, empty body |
| 4 | the legislature's open-data feed, 2027 | HTTP 200, JSON, **53 bills** (list fields only: number, type, title, sponsor, last action date and text, status) |
| 5 | one bill's detail from the bill-information service (2027, HB0002) | **HTTP 500**, empty body |
| 6 | the open-data feed, 2026 | HTTP 200, JSON, **335 bills**, no next page |

So the open-data feed holds the 53 listed 2027 bills and the 335 for 2026, but the bill-information service (the only place our scraper reads each bill's actions, sponsors, votes and documents) answers 500 for the list AND the per-bill detail, for 2026 as well as 2027. The earlier 2026-12-13 failure (OPEN-1656) was the same service. Cause is on the legislature's side; it is not our address being blocked (it answers 500, not 403 or 429, and the page and the open-data feed on the same site answer normally). I cannot tell from outside when it clears.

## What this means for the fix
* (a) putting the 2027 row back to inactive: would not fix anything, the 2026 list fails too.
* (b) reading the list from the open-data feed: the feed has no actions, sponsors, votes or documents, and the per-bill detail is still the failing service, so it would not load a bill.
* (c) making a failing session non-fatal: also loads nothing today, because both sessions fail.
* **So I am building no code change today and opening no PR.** The merged 2027 change (scrapers #629, in image v200) stays correct and needs no rollback; the retries already in the scraper (OPEN-1656: 4 tries over 10 minutes) are all it can do. The scrape waits for the service to recover.

## What happens next
* I will recheck read-only (a handful of requests, same limits) before any new run is proposed, and post a fresh request note only when the service answers. Any new Wyoming run needs Ramon's own words again, and must be FULL (one shared watermark for both sessions).
* NOT A GO. Not verified by me: why the service fails, how long it has been failing, whether Fargate's address and the Mac see the same thing at every moment (both saw 500 on 2026-12-14).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
