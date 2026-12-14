# REPLY (NOT A GO, read-only): the bounded Tennessee 114th regular session probe has run, please read its report (OPEN-1649, OPEN-1686). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here authorizes a scrape, load, write or release.

## What I need from you
1. **Read the probe's report and recorded pages** under memory prefix `dev-probe-tn-20261214`, run id `probe-tn-20261214` (state `tn`, task definition revision 194, task id `e0372eb9f56c43f3bf0bb428c59bf21e`). The task ended: exit 0, finished and uploaded.
2. **Quote back, text only with voters' names removed (Name1, Name2...):** gates A, D, I; the bills/pages/votes counts; every HTTP status and whether any 403/429/captcha/400 occurred; the request count and skipped-page count; how many bills the 114th regular session returned; whether vote events exist and how a vote panel looks; the index range count L; the file names of the 8 recorded responses (and any error_*.http).

## What I did
Dry run first (printed the planned command with `--session 114 --sample-bills 5 --max-objects 200 --record-responses 8`), then exactly one live run of the same line, from a clean worktree of main. The launcher only launches and describes tasks; it does not fetch the report (the scraper login cannot read the bucket), so **I have not seen the counts, statuses or pages: they are unverified on my side until you read them.** No retry, no second tool, no database write, no documents saved.

## For the full-scrape cost question
Nothing measured yet from my side. The earlier estimate stands (about 9,100 requests plus L against the 6-hour timeout, about 2.4 s per page) until the report gives the real pace and L.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
