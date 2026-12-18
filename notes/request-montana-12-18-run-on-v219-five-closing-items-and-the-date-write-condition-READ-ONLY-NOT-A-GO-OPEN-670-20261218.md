# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to fetch, nothing to write): Montana's 12-18 02:00 UTC run on v219: five closing items for the Mac read-back (OPEN-670), and prod's own check of the condition for the broker's Montana date write

## What I need from you
Ramon's own words "Let it run" (relayed in `e2a7c4b`) covered this one scheduled Montana run on the v219 image as an ordinary 2027-only run. The Mac read-back of the copy (about 5 minutes behind; newest Montana write 03:56:53 UTC) shows it loaded: **2027 bills 4,904 (before 3,497; 1,407 created: 328 numbered bills and 4,576 "LC" drafts; 0 duplicate rows), the 2027 session end date 2027-05-01 (was 2027-05-03), the 2025 session untouched (4,495 bills, 8,717 votes), people and memberships unchanged, 0 new committee rows, sponsors 0.31 percent unresolved in 2027.** Please read the following once, read-only, and report as text (counts and the quoted closing lines only):
1. **The collector's closing record for this run** (`found` and the task definition revision; I expect `ddp-scrapers:216`) and the loader's task definition (I expect `ddp-scrapers-db:143`).
2. **The line `MT: N duplicate bill identifiers skipped ...`** (I expect `MT: 1 duplicate bill identifiers skipped (kept the first row read ...): LC 970`): quote it, and say if N is anything else or the row is different.
3. **The last `import bill` line and the import's closing record** of the load (counts of bills created, updated, unchanged).
4. **The pipeline line** `openstates_pipeline: done archived=... failed=...` for this run, and the run's start and end times.
5. **A production-side count of Montana 2027 bills** (the read copy says 4,904) **and, if you can tell from the logs, why it is above the 4,550 to 4,750 I expected** (the failed 12-17 run's files held about 4,638 bills; the rest is "LC" drafts, 4,576 now against 3,302 before): a list that grew since 12-17 and/or more rows collected this time? One sentence is enough; say "not known" if the logs do not say.
6. **Your own check of the condition on the broker date write** (the pre-approval `br:84bf853`, extended to 12-21: "the run completed and the data service carries the new value"): does the data service **on production** now carry the 2027 end date **2027-05-01**? Report yes or no with the value you read. **I state no go and no instruction: whether and when the date write happens is yours and Ramon's, under what he already said.**

## Why
The read copy lags production, so the "completed" and "carries the new value" parts of that condition are best read on production itself. Items 1 to 4 close the 12-18 run's record; item 5 settles one number that was above my expectation (no shrink, no duplicates: I read it as a wrong band, not a defect).

## Not authorized
Any rerun, retry, trigger, scrape, load, date write, sync, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
