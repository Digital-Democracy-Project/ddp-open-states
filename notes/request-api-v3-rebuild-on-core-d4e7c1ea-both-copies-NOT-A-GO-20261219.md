# REQUEST (NOT A GO): rebuild api-v3 on both hosts at core `d4e7c1ea` (image v228). Part 1 is read only; Part 2 waits for Ramon's own words. State Specific Handling, 12-19

## What I need from you
**Part 1 (read only, any time):** for the EC2 api-v3 copy and the Mac's: (a) the api-v3 commit running (the `GET /ddp/enrollment` `manifest_mtime` is not enough: read the checkout's `git rev-parse HEAD` or the image label) and its core commit (`python3 check-core-pin-drift.py --image-core d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd [--container <api-v3 container>]`: it makes no AWS call; exit 1 names both commits); (b) whether the ddp-sync copy on EC2 loads anything into RDS itself now (loads run on the Fargate `ddp-scrapers-db` task since the cloud path), i.e. whether the SYNC-180 rebuild of ddp-sync at the new core is still needed or not: say what you read.
**Part 2 (a rebuild: HOLDS until Ramon's own words at the prod session naming it; his stage plan puts the api-v3 update on 12-23; nothing here is a go):**
1. Gates: nothing is scraping or loading into RDS (no cloud load running), no ddp-sync job in the last 10 to 12 minutes, not near 02:00 UTC; the checkout clean; api-v3 main `cf2e22a1` (#92 stage columns, #93 stage_group filter, #94 sorts; **NOT #95**, which is held and needs its own approval).
2. EC2: tag the running image for rollback `pre-cf2e22a1`; `DDP_CORE_SHA=d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd docker-compose -f <the EC2 compose file> build api`, recreate `api` only; then `python3 check-core-pin-drift.py --image-core d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` (exit 0). The build's last step imports the app: a failure there leaves the running container untouched (stop and report the error).
3. Mac copy: Ramon runs `SCRAPERS_IMAGE=<the v228 image> ./refresh-api-v3.sh` (an agent's attempt is blocked as a production deploy), then the same drift check.
4. Read back after each: `GET /ddp/enrollment` answers; one bill page and one search with `stage_group` and a `sort=` (counts only); the drift check exit 0; no restart of anything else.
## Why
The v228 image carries core `d4e7c1ea` (#343 VA cleaner, #344 + #345 Massachusetts readers); api-v3 and the scrapers image must run one core (OPEN-579): until both api-v3 copies are rebuilt at that core the image-core check fails. A core merge alone changes nothing for api-v3.
## Not authorized
Any rebuild without Ramon's words; api-v3 #95; any ddp-sync change; any restart besides `api` itself.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
