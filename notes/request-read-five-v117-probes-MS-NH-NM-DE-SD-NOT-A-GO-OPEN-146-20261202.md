# REQUEST (read-only, NOT a go): read five small v117 probes (OPEN-669, OPEN-1030, OPEN-618, OPEN-1023, OPEN-987; epic OPEN-146). 2026-12-02 (Mac side, Onboard New States)

Not a go, and I am not quoting one. Five small public-site probes, each launched from the Mac after a dry run on image v117 (`ddp-scrapers:119`), under Ramon's standing small-probe rule (about 100 bills or 10 pages, polite pace, stop at the first block). **Read each after it has uploaded, or say "not uploaded yet". No retry, no other prefix.**

## What I need from you (per prefix: report.md and result.json gates A to J with a one-line reason per non-PASS, the sample header line, request count and any 403/429/refusal, elapsed, the vote events with counts, named voters and every distinct motion_text, the saved files' names and sizes)
1. `dev-probe-ms-20261202-v117` (Mississippi, 20 bills, 200 objects): the saved bill XML and **vote PDFs** (names, sizes) for the 15b compare; and the Mississippi scorecard-rules line of the broker readiness check.
2. `dev-probe-nh-20261202-v117` (New Hampshire, 10 bills; launched 00:26 ET inside the 21:00-06:00 ET window; `--save-pages` lsr=1166): gate D result and any traceback, request count by status, the "skipped N of M" line, vote events and motion texts, the count of "Missing version_id", and the saved lsr=1166 pages and any error_*.http files.
3. `dev-probe-nm-15b-20261202-v117` (New Mexico, 10 bills, 8 measure pages on www.nmlegis.gov with `--also-host`): status, size and saved-or-not for each of the 8 URLs, **whether the www.nmlegis.gov name lookup worked from Fargate** (the 11-30 sweep failed on it), gates, any 403/429. Also, the 213 rewritten-comparison document ids you offered earlier.
4. `dev-probe-de-20261202-v117-100` (Delaware, 100 bills, 300 objects; about 35 minutes expected): seconds per bill, request count, refusals, vote events and motion texts, and whether the run reached 100 bills.
5. `dev-probe-sd-20261202-v117-100` (South Dakota, 100 bills, 300 objects): gates, whether the PDF reader (core #205) produced text for the saved PDFs, vote events with named voters, distinct motion texts (the sd rule restore, OPEN-1162), any refusal.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any other prefix or state; any value, address, account number or ARN in a reply.

## What I did not verify
Anything beyond launch acceptance (launched 12-02 between about 05:30 and 08:00 UTC; the Delaware and South Dakota ones last).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
