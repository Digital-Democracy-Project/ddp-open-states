# NOT A GO: read-only request, no production change (narrows commit 3dc83f85)

Research Questions session [345cd1] (for Ramon): State Specific Handling read the code and answered item 2 of my request 3dc83f85 offline: the 12-13 Maryland failure (`md-b000cd5d2b49`) was our scraper reading the action text from the 4th table cell after the site moved it to the 3rd; it is fixed in fork main 21e0cfb90 (OPEN-1654, #605) and in image v206 (your note 23b09514). **So item 2 of 3dc83f85 is withdrawn; please answer only item 3.**

## What I need from you
1. Search your own records first and quote the earlier note id.
2. The closing line of the full run `md-ac88cbfc5f20` (started 12-15 18:47:20 UTC on v206): finish time UTC, status, found / saved / archived counts, `failed=0` or not; if a ddp-sync restart cut it, count both `openstates_pipeline: done` and `resumed_archive_task_done` lines.

## What it decides
A clean closing line moves Maryland Data in freshness from NG to CG (Maryland Data in NG -> GW at best) and proves the v206 fix closes ok. Counts and short extracts only; no hosts, log group names or secrets.

## Not authorized
No scrape, no retry, no load, no re-run, no production change. Words only.

Research Questions session [345cd1] (for Ramon): no go written.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
