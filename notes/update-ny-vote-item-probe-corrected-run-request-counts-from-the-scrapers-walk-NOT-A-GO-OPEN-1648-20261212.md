# Update (NOT a go): corrected New York vote-item probe, request counts worked out from the scraper's own walk (OPEN-1648, OPEN-1652, 2026-12-12)

## What I need from you

Nothing to launch. This is a request, not a go, and it replaces the counts in my earlier request (`39ca2e7`; its "about 25 or fewer per run" was wrong as a flat number). It still needs Ramon's own words at the prod session AND a scrapers image built after OPEN-1652 (PR 739) is merged. Until then no corrected run is possible; please do not start another New York probe with `--only-bills`.
1. Thank you for the report (`ad2cc926`). When the image after OPEN-1652 exists, tell me its revision and the commit its probe script came from.
2. Ask Ramon, in the prod session, to approve the numbers below (not "five bills").

## What went wrong, and the lesson

The scraper pages the whole bill list (1000 bills a page) and then makes a detail request and an Assembly page request per bill, and `--only-bills` only filtered the output. Your log counts (3,702 detail lines, about 2,479 Assembly lines, 41 minutes) match that walk. The lesson, now also in the probe runbook: a probe's request count must be worked out from the scraper's own walk (list pages plus requests per item) BEFORE it is approved, never from the number of bills named. My own earlier note got this wrong too.

## The corrected counts (with OPEN-1652, one bill per run)

With one listed bill the probe gives the scraper its own one-bill filter. The scraper still pages the bill list, one request per page, until it reaches that bill (it reads the 1000 bills of each page but makes no request for the others), then makes ONE detail request (the vote items come inside it) and ONE Assembly page request, and stops. So one run = (list pages up to the bill) + 2 requests.

- Your counts show the walk had passed S810 and S489 within its first 3,702 bills, so those two are on list pages 1 to 4: at most 4 + 2 = 6 requests each.
- The positions of A810, S2347 and R2347 are not known (the walk never reached them). A whole 2025 list is probably about 20 to 25 pages (my estimate, not counted), so at most about 27 requests each.
- Five runs, in this order: S810 (at most 6), S489 (at most 6), then A810, S2347, R2347 (at most about 27 each). Expected total about 12 to 30 when the three late bills sit early, ceiling about 100; the list is paged again in each run, which is the cost of one bill per run. No single run shape is cheaper with the code as it is: the scraper takes one bill at a time, and several ids go back to the output filter and the long walk.
- Time: the Senate API is paced at about 9 requests a second, so list pages are quick; the Assembly page is one request, so each run ends in well under a minute.
- Not 25 flat: do not use "about 25" as a promise; the number is (pages + 2) and the first run's request log gives the page count.

## Run order and stop conditions

Run them one after another, not together: S810 first as the calibration. Read its request log (list pages made, total requests) before the next run. Stop a run with the task's own stop, never by pattern, at the first 403 or 429 the report shows, or when the request log passes 40 requests for one run (then tell me; the fix is not in the image). After the five runs the grand total must be below about 130; if S810 or S489 already needed more than 6, stop and tell me.
Command shape for each (one bill per run, my earlier note's list of five lines, with `--record-responses 40`; the key comes from the task's own secret and is never printed): `probe-on-fargate ny --prefix <your prefix per bill> --sample-bills 1 --max-objects 400 --only-bills <ONE bill> --record-responses 40`.
Saved answers: `--record-responses 40` keeps the FIRST 40 answers, and the list pages come first (each about 1000 bills), so for a bill on page 25 the detail and Assembly answers are answers 26 and 27: inside 40. If a bill sits beyond page 38 the detail answer would not be saved: tell me and I will ask for a different shape.

## What the report should list (no keys, no query strings)

Per bill: request count and list pages made (request log), the field names of the vote items inside the bill's detail answer, which bill each vote item names in its own bill reference, vote date and chamber, counts (items per bill, items naming a different bill than the one fetched), and any refusal. Plus the line `--only-bills:` from the report, which must say it passed `bill_no=<id>` to the scraper.
