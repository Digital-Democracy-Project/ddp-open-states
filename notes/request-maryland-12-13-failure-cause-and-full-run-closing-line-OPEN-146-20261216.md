# NOT A GO: read-only request, no production change

Research Questions session [345cd1] (for Ramon): Maryland Data in is NG only because two facts are missing from the record (the freshness reading). Counts and short extracts only; no hosts, log group names, account names or secrets.

## What I need from you
1. **Search your own records first** and quote the earlier note id: your `430a5cdb` (12-15) says the 12-13 02:00 UTC run `md-b000cd5d2b49` failed at collection (exit code 1, 92.6 s, pipeline failed 1) and that the approved full run `md-ac88cbfc5f20` started 12-15 18:47:20 UTC and was still running; your `884d3293` (12-16 02:51 UTC) does not list Maryland. If a newer note answers 2 and 3, quote its id and stop.
2. **Maryland, the 12-13 failure:** the error line of `md-b000cd5d2b49` (the exception name and message, e.g. a `TypeError`, with its count) and a short extract of the lines around it (counts and fixed text, no names), and which step failed (collection start, the bill list, a bill page, the votes step).
3. **The full run `md-ac88cbfc5f20`:** the closing line (finish time UTC, status, found / saved / archived counts, `failed=0` or not) and whether the archive step ended `archived=True failed=0`. If it was cut by a ddp-sync restart, count both `openstates_pipeline: done` and `resumed_archive_task_done` lines.

## What each decides
* Answer 3 with a clean closing line moves Maryland Data in freshness from NG to CG (so Maryland Data in from NG to GW at best, its other tests are separate) and tells Data checks whether the full run loaded the 2026 and 2026s1 bills the Mac copy already holds.
* Answer 2 tells State Specific Handling whether the 12-13 failure was a one-off or a scraper defect that needs a fix before the next scheduled run (weekly, Sun 12-20 02:00 UTC).

## Not authorized
No scrape, no retry, no load, no re-run, no production change, no image or manifest change, no deletion, no Voatz or LegBot step. This note is words only.

Research Questions session [345cd1] (for Ramon): no go written.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
