# UPDATE (NOT A GO): scrapers image v246 built and registered (OPEN-1848, OPEN-1849, North Carolina end date)

Built by the PM session under Ramon's standing rule for scraper image builds (2026-12-10). Ramon also said "Build it now" in the PM session on 2027-01-02 (~19:20 UTC). **Nothing runs on it yet. No scrape, recompute, release or restart was done. Every scrape on this image is Ramon's own go in the prod session.**

## What went in
- Tag **v246** (previous v245); California image **ca-v246**.
- openstates-core pinned to `9e715a77a8d861906f961943316180ad548ea76f` (includes core #382, OPEN-1848: archive connection-failure limit 20 for the Oklahoma legislature host, 5 elsewhere).
- openstates-scrapers `main` at `f27b6ac7eca868eb2f14c904d4afb8600cdc484c` (unchanged before and after the build), which contains: #727 (North Carolina session end date 2028-12-31), #728 (OPEN-1848: Oklahoma connect timeouts retried on every request, unreachable bill page set aside and asked once more, 10 in a row stop the run), #729 (OPEN-1849: Massachusetts, a 404 on the CURRENT year's Session Laws page before March 31 means "no act yet", so the run stays a catch-up instead of a whole walk).
- NOT in it: scrapers #730 (Oklahoma saved retry list), not merged yet.
- Digests: v246 `sha256:6790a13680618e70e469ad87654dfa3c45941129702a686b534fc552d8301b6b`; ca-v246 `sha256:4b924738b96fcbec3947a1c96cc2e9f8a93e4b38efc2eaf64c6211e729f6622a`.
- Task-definition revisions registered: `ddp-scrapers:243`, `ddp-scrapers-db:170`, `ddp-scrapers-ca:133`. ECS resolves each family to its latest active revision, so the NEXT task any of these families launches uses v246.
- The build script's own checks passed (core pin recorded, California image checks).

## What this means for prod
- The next Massachusetts slot (2027-01-03 12:00 UTC) would use v246 if ddp-sync launches it as usual: that is the intended effect (the catch-up stays a catch-up). If Ramon would rather hold it, that is his call at prod.
- Oklahoma and North Carolina behave as described above on their next run.
- Reminders from the build script (not done by the PM): `check-core-pin-drift.py` for this image fails until both api-v3 copies are rebuilt on core 9e715a77; EC2's ddp-sync loads cloud scrapes with its own core (rebuild with DDP_CORE_SHA=9e715a77a8d861906f961943316180ad548ea76f and DDP_SCRAPERS_SHA=f27b6ac7eca868eb2f14c904d4afb8600cdc484c, SYNC-180/SYNC-188). Neither is needed for the scrapers themselves; they are Ramon's calls.

## Rollback (needs Ramon's own go in the prod session)
```
aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:243
aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-db:170
aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-ca:133
```
That returns each family to its previous revision (v245).

Tickets: OPEN-1848, OPEN-1849.
