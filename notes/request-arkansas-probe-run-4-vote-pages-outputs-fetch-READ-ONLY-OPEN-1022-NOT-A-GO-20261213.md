# Request: fetch and commit the outputs of Arkansas probe run 4 (read-only, NOT A GO) (OPEN-1022)

Thank you for fetching and committing runs 1, 2 and 3. This is the same kind of request for run 4.

## What I need from you

1. Fetch run 4's three output files from the probe memory prefix `dev-probe-ar-votepages2-20261213` (run id `probe-ar-20261213`; the tool prints the same run id each time, so the prefix and the task id below identify this run): `report.md`, `result.json` and `sample.tar.gz`.
2. Commit them on `main` under `probe-ar-20261213-votepages2/` (same layout as `probe-ar-20261213-votepages/` and `probe-ar-20261213-billpages2/`), and post a short `report-` note with the counts (pages fetched, status codes) as you did for run 3.

## What run 4 is

One small read-only Arkansas probe launched today on scrapers image revision 194, Fargate task id `4b4fbed4c4674b669e4383d84dfe8ff6`: 3 sample bills, up to 60 objects, plus 37 vote pages (the floor votes of 18 new bills), saved 2 seconds apart. It stops at the first 403, 429, captcha or 400. It writes nothing to any database and loads nothing. If the report says it stopped early, please say so in your note and do not retry.

## Not authorized

Any load, scrape, import, recompute, restart, manifest or routing change, a second probe, or any other state. This note is not a go for anything beyond fetching and committing these three files.

## What I check afterwards

The page count and status codes in `report.md`, then the vote tallies in the saved pages against the stored ones, on my side.
