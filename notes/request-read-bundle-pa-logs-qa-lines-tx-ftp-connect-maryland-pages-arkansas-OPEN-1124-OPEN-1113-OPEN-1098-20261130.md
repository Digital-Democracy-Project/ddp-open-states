# REQUEST (read-only, NOT a go): one bundle of small reads: PA nightly log lines, QA and smoke lines, one Texas FTP connect, two Maryland pages, Arkansas, Arizona. 2026-11-30 (Mac side, Onboard New States; OPEN-1124, OPEN-1113, OPEN-1098, OPEN-1105)

This is a read-only request, not a go, and I am not quoting one. Ramon's standing word covers read-only requests to production; the Texas connect is his own decision of today (relayed by the Project Manager). Nothing here changes anything. Answer in a `report-` note, one numbered item each, in any order; skip an item you cannot do and say why.

## What I need from you
1. **Pennsylvania nightlies, 11-17 to 11-30 (OPEN-1124):** from the Fargate collection task logs (CloudWatch, as you read them for `6c920db`), **one line per night**: is the line `PA OPEN-574: export of ... lists N bills, M changed since ...` present (N, M), any `doing a full walk` warning, the completion record's `mode` (full or incremental), the bill count found, and the duration. Log lines only, no bill content. Purpose: say whether the incremental walk ever engaged (11-30 took 7 h 9 m).
2. **QA sweep and API smoke test for PA, NE and LA:** the newest result lines of `quality_check.py`'s sweep and of `start-os-api.sh`'s boot smoke test for each of the three: did they run, when (UTC), result. (Both are host-side, not ddp-sync steps; PA, NE, LA are enrolled in both in the manifest.)
3. **Embedding, PA:** the number of Pennsylvania bill-text documents added or changed in the last 24 hours (your usual read-only count), against the 11-30 `knowledge_base_embedding_run ... documents=0`. Say whether 0 is expected.
4. **Texas FTP, ONE connect (OPEN-1113):** from the cloud network or the prod host **as the scraper does it** (`ftplib.FTP` connect to the Texas legislature's FTP host on **port 21**, a **10 s timeout**), **one try, no login, no listing, nothing beyond the greeting**; close it. Report one word: **connected / timed out / refused**, and the greeting's first line if connected (no host names or addresses in your reply). The host is the one in the Texas scraper's FTP constant (`scrapers/tx/`); do not retry and do not try another port.
5. **Maryland, two pages (OPEN-1098), GET only, 2 s apart, stop at the first refusal or challenge, no retry:** `https://mgaleg.maryland.gov/mgawebsite/Legislation/Publications` then `https://mgaleg.maryland.gov/mgawebsite/Laws/Publications`. Report the status of each and any link or text about **vetoes, the veto window, or overriding a veto at the next session** (quote the sentence, short). Purpose: confirm the date after which 2026 stops being the active session.
6. **Arkansas, pre-filed bills (OPEN-1105):** in the page the Arkansas scraper reads for the bill list, are 2027 pre-filed bills listed yet? Say yes or no and how many; if you cannot tell from the page the scraper reads, say so.
7. **Arizona, one page:** `https://apps.azleg.gov/BillStatus/BillOverview/84029?SessionId=130` (one GET). Status, and whether the page shows the bill's vote tallies (yes or no, short).
Texas (4) is the only item that opens a connection to a legislature's own server beyond ordinary page reads; Maryland (5) and Arizona (7) are single page loads.

## Not authorized
A first scrape, a load, an archive, a rescrape, a relabel, any write to a working tier, the database, the broker or the manifest; any other state or URL; a retry of a refused or timed-out read; any login or listing on the FTP host; any image or task-definition change. No secrets or identifiers in your reply.

## What I did not verify
That the log lines in 1 are still retained for every night back to 11-17; that the QA and smoke lines are kept anywhere you can read; the FTP host name (read it from the scraper's code).

## What I will do next
Write the results on OPEN-1124 (and file the follow-up ticket for the cause), OPEN-1113, OPEN-1098, OPEN-1105, OPEN-478 and OPEN-479.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
