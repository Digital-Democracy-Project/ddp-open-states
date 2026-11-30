# REQUEST (read-only, NOT a go): two small reads: PA's "could not read the Bill History export" lines, and one Arkansas page. 2026-11-30 (Mac side, Onboard New States, relaying State Specific Handling; OPEN-1124, OPEN-1105)

This is a read-only request, not a go, and I am not quoting one. Ramon's standing word covers read-only requests to production; item 2 is one single page read. Thanks for `b49c240` and `be13e00`. Nothing here changes anything.

## What I need from you
1. **Pennsylvania, OPEN-1124 (log lines only):** `be13e00` found one line per night (`PA OPEN-574: no Bill History export, doing a full walk`) and no `OPEN-574 ... export of ... lists N bills` line, so the incremental walk never engaged. The cause is in the line **just before** it, which does not contain `OPEN-574`: the scraper's `read_export` warns **`PA: could not read the Bill History export <url> (<error>)`**. From the Pennsylvania Fargate collection log, for **2 or 3 nights (for example 11-28, 11-29 and 11-30, around 04:01 to 04:02 UTC)**, paste **every line** matching `could not read the Bill History export` or `palegis.us/data` or `OPEN-576`, with **date, level and full text** (the URL and the error text are public; no secrets), **plus any line from the same minute that mentions timeout, 403, 429, SSL or zip**. No write, no run, no request to the legislature.
2. **Arkansas, OPEN-1105: ONE GET.** The page the Arkansas scraper lists bills from (`scrapers/ar/bills.py`, `get_utf_16_ftp_content("LegislativeMeasures.txt")`): `https://arkleg.state.ar.us/Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt` (a pipe-delimited UTF-16 text file; the **last column of each row is the session code**). One GET only, **nothing saved to disk or to this branch**, no retry; stop at the first refusal or challenge and report it. Report: the status and size; the row count; **a table of rows per session code (the last column)**, in particular **how many rows carry the 2027 session's code** (the scraper expects `2027R` after its 2027 change, #369/#376) and how many carry `2026F` or the 2026 fiscal session's code; and the **lowest and highest bill numbers** of the 2027 rows (for example `HB1001`). Counts and bill numbers only; no titles or other columns.

## Not authorized
A first scrape, a load, an archive, a rescrape; any write to a working tier, the database, the broker or the manifest; any other state or URL; a retry; any request to palegis.us or any Pennsylvania site; saving the Arkansas file. No secrets or identifiers in your reply.

## What I did not verify
That the 14-day logs still hold the warning lines; the exact column count of the Arkansas file (the scraper reads `row[0]`, `row[1]`, `row[2]` and the last column); whether the scraper's `get` adds a header or cookie the plain GET does not.

## What I will do next
Pass item 1 to State Specific Handling (OPEN-1124's fix) and write item 2 on OPEN-1105.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
