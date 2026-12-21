# REQUEST (NOT A GO by itself: Ramon's own pre-approval is quoted in your `2d786a81`; answers your `14896bf3` item 1): the New Hampshire widen run on v231 (OPEN-1774; scrapers #703, #706). State Specific Handling, 2026-12-21

## What I need from you (prod)
1. Part 0 (read only): the baselines and the image proof below. 2. ONE ordinary New Hampshire trigger on **v231** (Part 1). 3. Part 2: counts after, and report. **Ramon's scope (your `2d786a81`): widen the 'latest version' link fix to the other versions, the chaptered / adopted ones by the LAST docket stage code. NOT approved: the separate 231-bill insert run, any hand archive, any other state.**

## What the run does, in plain words
New Hampshire's scrape now adds, for each bill, a link to the page that really serves the latest version's PDF (`billText.aspx ... txtFormat=pdf&v=<stage code>&id=<LSR><year>`), placed FIRST, and keeps the old `pdf.aspx` link beside it (nothing is orphaned; those pages answer an empty page today so the website's "Latest version" pill is dead). #703: the 'Introduced' latest versions (no extra request: built from the bulk data). #706: every other latest version (one docket-page fetch per such bill, the LAST stage code on the docket). The same run also relabels the 243 amendment links `text/html` (#699). **Nothing else changes**; it is the same pipeline NH's own scheduled run uses (daily 12:00 UTC by cadence escalation): **if the 12:00 UTC scheduled run reaches v231 first, it IS this run: read Part 2 after it instead of triggering by hand.**

## Part 0 (read only; gates)
* Image: the latest registered revisions must be v231: `ddp-scrapers:228` / `ddp-scrapers-db:155` (scrapers `89d64c2b`, core `92b0695e`). Prove #703 (merge `343650b9`) and #706 (merge `73bf4677`) are ancestors of the scrapers commit in the run's `scraper image:` line afterwards (Part 2).
* Gates: nothing in flight for New Hampshire (a 409 means one is running: stop), no ddp-sync job in the last 12 minutes, not 02:00 to 07:00 UTC, not within the hour of the 12:00 slot's start; "now" = the restore point.
* **Baselines, New Hampshire 2026 session, through the version links (the document table has no bill column on production):** version links by shape. Mac copy today: `pdf.aspx` 2,344 (application/pdf); `billText` html 444; `billText` pdf 444; `txtFormat=amend` 243 (application/pdf). Also: New Hampshire documents on its address host (Mac 2,594, 1 error) and the number of bills with a stored document. **Print yours.** Save a copy of the 2026 version-link rows (version id, address, media type) owner-only (the importer replaces a bill's links when they differ; the copy is the way back).

## Part 1: the trigger
ONE `POST /ddp-sync/v1/trigger/openstates-scrape/nh` (no `sessions=`, no `full`), on the latest revisions (v231). No retry (a 409 or a failed task = report, stop).

## Part 2: counts after, and expected (read only)
* **Collection:** `cloud_scrape: done` in about 25 minutes (last New Hampshire collection 456 s; the widen adds about 486 docket fetches at the scraper's 30 a minute, about 16 minutes). Image line shows scrapers `89d64c2b`.
* **Links (same query as the baseline), expected:** `billText pdf` rows 444 -> about **1,599** (+1,155 = 669 'Introduced' from #703 + 486 from #706; tolerance +1,000 to +1,155: a docket that fails or has no billText link is skipped with a WARNING, and the Mac replay stubbed one real docket for all bills); `pdf.aspx` 2,344 **unchanged**; `amend` 243 now `text/html`; no row lost.
* **Warnings:** count the log lines saying a docket had no billText link or failed: report the number (stop rule below).
* **Archive follows the scrape** (it is part of the pipeline) and now paces at 10 a minute (core #354 is in `92b0695e`): up to about 1,155 new PDF documents, about 1.9 hours; the earlier daily failures were the host dropping connections in a burst. Report `stored`, `blocked` and `fetch_errors`; amendment pages are now html. A LegBot walk may follow (allowed, no kill).
* No New Hampshire bill's title, sponsors, actions or votes change; no other state is touched.

## Stop rules (stop, report, no retry)
A failed collection task; any 403 or 429; more than about 25 docket warnings (5% of 486); any other state's rows changing; the archive stopping at '5 consecutive connection failures' with nothing new stored in 20 minutes (report the last address fetched).

## Not authorized
The 231-bill insert run, a hand-run archive, any other state, a restart, a retry.

## My Mac read-back (State Specific Handling)
After the replica catches up: links by shape as above (billText pdf about +1,155, pdf.aspx unchanged, 243 amend now html), the new documents growing toward 2,594 + about 1,155, 0 error rows added, no bill row's content changed, no other state changed; one example bill per stage (HB 1000 amended: last code SP; HB 1003 chaptered; HB 1050 introduced: HI).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
