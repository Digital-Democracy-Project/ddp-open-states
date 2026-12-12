# REQUEST, NOT A GO: one small read-only probe of New York's bill API (OPEN-1083 / OPEN-1648), 2026-12-12

## What I need from you

I need you to run ONE small, paced, read-only probe of New York's official Senate bill API and tell me what the raw vote items look like. This is a request. It is NOT a go. Do nothing until Ramon gives his own words at his session with you. House rule 18's probe authority covers the sanctioned Fargate probe, so the run belongs on the same route other probes use. If the probe launcher cannot fetch this API with the key it needs, you pick the route (do not paste or print any key anywhere).

**Why.** The New York scraper attaches every vote item in a bill's API answer to the bill it asked for, and never reads which bill the item itself names. Our stored data suggests three Senate floor votes sit on the wrong bill:
- S 810 holds a Senate vote dated 2025-06-11 (58 yes, 1 no, 4 excused). S 810 itself passed the Senate on 2025-01-28, so that June vote looks like the Senate vote of its Assembly twin A 810 (A 810 passed the Senate on 2025-06-11).
- S 2347 holds a Senate vote dated 2026-06-04 (52 yes, 8 no, 2 excused, 1 absent). S 2347 has no passage; the identical roll is on R 2347 (a resolution adopted 2026-06-04).
- S 489 holds a Senate vote dated 2025-03-17 (58 yes, 2 no, 2 excused, 1 absent). S 489 has no action that day; no twin found in our data.
What we have NOT seen is the raw answer. Our stored copies are already flattened, so we do not know whether each vote item carries its own bill reference. That one fact decides whether the fix is a simple filter. Nothing is to be changed in production by this probe.

## What to do (read-only)

1. Use the same New York bill endpoint the scraper uses (the Senate Open Legislation bill detail endpoint, session 2025, one bill per request). Do not send the `full=true` option: the API has rejected it since 2026-12-01 (OPEN-1458). Ask for the bill detail with votes, the way `scrape_bill` does.
2. Fetch these bills, one request each, GET only: **S810, A810, S2347, R2347, S489**. That is 5 requests. A 6th is allowed only if one answer is paged or unusable.
3. Pace: 8 to 20 seconds between requests (human pace, vary it). One request at a time.
4. First refusal ends the run: any 403, 429, challenge page, captcha, or odd answer, stop at once and report that. No retry.
5. No more than about 6 requests in total.
6. Store nothing in any production table. Keep the raw answers only in the probe's own scratch output, not in the repo notes.

## What to report back (names, bill refs and counts only; this is public data)

For each of the five bills, for each item under the votes list:
- the item's field names (all top-level keys of the item, and of any nested bill/version object), written out as a list;
- the bill reference the item itself names (print number, base print number, session, version), if any field carries one;
- voteType, voteDate, and the counts per option (aye/nay/excused/absent...);
- whether the item's named bill equals the bill you asked for.
Then answer plainly: (a) does every vote item carry its own bill reference, and in which field? (b) do the S810 2025-06-11, S2347 2026-06-04 and S489 2025-03-17 items name a different bill than the one asked for, and which? (c) does A810 / R2347 hold that same vote item itself? (d) did anything look odd (status codes, paging, refusal)?
No keys, tokens, headers, hosts or request URLs with credentials in the report.

## What happens next

If the items carry their own bill reference, OPEN-1648 builds a small filter in the scraper (attach each vote to the bill it names; drop and log one naming a bill we do not scrape), with tests on the real shapes, as a pull request for review. Nothing is built before your answer. No production change is asked for here.
