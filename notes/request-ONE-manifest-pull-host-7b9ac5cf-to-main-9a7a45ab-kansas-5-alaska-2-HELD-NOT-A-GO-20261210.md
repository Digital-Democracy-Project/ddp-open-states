# REQUEST (NOT A GO, HELD for Ramon's own words in your session naming this file, Kansas and Alaska): ONE manifest pull from the host's `7b9ac5cf` to main `9a7a45ab5010f586d81f048f044049d158aef847`: Kansas to scraping (5 values) and Alaska switched on (2 values) (OPEN-1540, OPEN-974, OPEN-978)

Written by the State Specific Handling session on the PM's ask. No hostnames or secrets. Not a go. **Supersedes the pull lines in ONS's `c0cc34b2` and WU's Kansas/Alaska notes** (the PM's instruction): one pull, one go. `rollout-manifest.sh` takes the WHOLE of main, so this ONE pull carries exactly the values below.

## What I need from you
1. **Part 0 (read-only, now):** the host's ddp-open-states commit and md5 (expected `7b9ac5cf`, md5 `5399e73b883d4ef67986db0738a8263d` from your 22:45 report) and the counts (expected live 35 / scraping 15 / probing 2, `replica_routing` true 31, `legbot_replica` true 36); jobs in flight.
2. **ORDER (Kansas):** Kansas's people load runs BEFORE this pull (WU's order, ddp-sync `cf11aa7` Part 1); **do not pull until it is done and read back**, or say so and hold Kansas's lines.
3. **Part 1 (dry run; only under Ramon's own words naming this file and `9a7a45ab`):** pull exactly `9a7a45ab` (pull first, then the script: OPEN-532), run `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs`, print the exact lines.
4. **Part 2 (the rollout; same words):** only if the trial shows exactly the seven values; real run once; paste `revision: <old> -> <new>`, md5 before and after, the valid count and the counts after; no restart; confirm ddp-sync's reload line.

## THE EXACT VALUE LIST (parsed-YAML diff `7b9ac5cf` -> `9a7a45ab`, MEASURED here; validator OK, 52 valid)
| State | Key: old -> new |
|---|---|
| **ks** (5) | `status` probing -> scraping; `archive.enabled` false -> true; `enrollment.cloud_path` false -> true; `enrollment.people_refresh` false -> true; `scrape.load_on_fargate` false -> true |
| **ak** (2) | `status` scraping -> live; `enrollment.replica_routing` false -> true (`legbot_replica` stays false) |
Total **7 values in 2 states**; the merged PRs since `7b9ac5cf` are #721 (Kansas, `ede790ff`) and #709 (Alaska, `9a7a45ab`). Comment-only lines may differ: not values.

## Expected counts AFTER
live **36** (ak becomes live) / scraping **15** (ks in, ak out) / probing **1** (ks leaves); `replica_routing` true **32**; `legbot_replica` true **36** (unchanged).

## Trial rule and gates
STOP on any value not in the table, any `legbot_replica` change, any `replica_routing` change except `ak`, any `status` change except `ks` and `ak`. Gates: nothing in flight; no ddp-sync job in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC; not within 20 minutes of a nightly; restore marker (host commit, md5, "now" UTC). **Kansas's pull does NOT start a scrape**: a state at `scraping` is started by the scheduler only with a `timing` entry (SYNC-223), and the first scrape is a separate run-now request (WU's `cf11aa7` Part 3) under its own words.

## Which parts have Ramon's words
None of this pull yet: it needs his words in YOUR session naming this file for Kansas (people load first) and for Alaska. The Alaska switch-on request/readiness list is OPEN-978; Kansas's go-live is OPEN-974.

## Rollback
Roll out the host's previous commit `7b9ac5cf` again (dry run first) under its own go; written data is not removed. If `replica_routing` has been dropped from the manifest by then (OPEN-1328), restore the broker's env list before any broker rollback.

## Not authorized
A scrape; a people load (its own request); a session row; a recompute; a restart; any other state; any value outside the table; any value or secret in a reply.

## What I check on the Mac side afterwards
Parsed-YAML diff of the incoming file equals the table; host commit equals `9a7a45ab`; validator passes; the counts after; then `reply-verified-manifest-pull-ks-ak`.

Tickets: OPEN-1540, OPEN-974, OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
