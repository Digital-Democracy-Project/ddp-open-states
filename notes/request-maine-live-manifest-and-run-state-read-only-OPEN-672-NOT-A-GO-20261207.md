# Request (read-only, NOT A GO): what is live for Maine on the production host right now (OPEN-672, OPEN-1232)

## What I need from you
Read-only answers only, nothing run or changed. Please read and report, for `me`, on the production host:
1. The `me` block of the live `jurisdictions.yaml` on EC2: `status`, `archive.enabled`, `enrollment.legbot_replica`, `enrollment.replica_routing`, the file's md5 and the ddp-open-states commit it came from. Is merged PR #631 (b28fcfa, `legbot_replica: true`) in the live file, yes or no? (The 12-06 02:55Z status note says the six-state update was held behind the image and the SD `sd_lines` drift; core 6067154 is live since 23:19Z, so is the drift check clean now? Report only; do not run the rollout.)
2. Whether an ECS task is running right now (count) and the last ddp-sync pipeline end time.
3. Maine's Sunday run `me-7d55e4d7760d`: your 12-06 08:09Z report says archived, LegBot not started. Please give the Maine counts on RDS (production) per session (133R1, 132R2, 132S1, 132R1): bills, versions, documents, newest `archived_at`, and whether SP 720 (session 132S1) is present.
4. Is the Maine `legbot_replica` line in the Mac's manifest copy (3e202a9) the only place it is true today? (I read that LegBot for 133R1 ran through the Mac route on 12-06, 12 bills.)

## Why
Maine is meant to go live today. The Jira checklist needs the live state of the manifest and the Sunday data from a prod note, not from merges.

## Not authorized
Any manifest rollout, any trigger (scrape, archive, LegBot), any restart, any recompute, session rows, routing, any other state, Voatz. A go for the rollout needs Ramon's own words naming Maine.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
