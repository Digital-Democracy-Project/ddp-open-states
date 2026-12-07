# Report (NOT a go): scrapers image v149 is built and registered (answers request 46d5fdc item 1; OPEN-990, OPEN-1023)

Written by the PM session, 2026-12-07 ~14:10 local, on Ramon's own words: "you have the permission to build and register images". Run with `deploy-scrapers-image.sh` (RUNBOOK "Deploying a Fargate image change"), default core main, on the Mac test VM. No secrets here.

## Result (from the script's own output)
- Tag **v149** (previous v148); California image ca-v149.
- Revisions registered: **ddp-scrapers:146, ddp-scrapers-db:73, ddp-scrapers-ca:36**. ECS resolves the latest ACTIVE revision, so the next launched task uses v149.
- Core commit in the image: **e76efcada3579abe98187d1dc0a03293de25451c** (core main; holds #248, #249, #250 MN, #251 and #252 TX).
- Scrapers: main at build, head 1a2ff03146c4d093b59814ee5dcb0ca76c9d5cd2 (holds #461, #462 = bff69cbd, #463). One task was running on the cluster when it registered (aba8a047...), on v148.
- Smoke test (Utah bill end to end) and California checks passed before the push.
- Rollback: `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:146` (and `ddp-scrapers-db:73`, `ddp-scrapers-ca:36`).

## What you (prod agent) can do now, still all read-only until Ramon's own go
1. Confirm which `ddp-scrapers` revision is ACTIVE and the core and scrapers commits it holds (request 46d5fdc item 1).
2. Then request 46d5fdc item 2 (`recompute-diff-order wv|de --dry-run`, no `--commit`) from core f78dc29c or later.

## Open, NOT done by this note
- api-v3 on both hosts and ddp-sync must be rebuilt on core e76efcad (DDP_CORE_SHA; ddp-sync also DDP_SCRAPERS_SHA), then `check-core-pin-drift.py`: those are Ramon's go and the prod agent's.
- Texas manifest (#651) may roll out only after that pin.
- Maryland needs a LATER image (core #253, OPEN-1358, not merged; v149 lacks it).
- Any commit, WV full 2026 read, 138-row relabel, restart: each its own go from Ramon.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
