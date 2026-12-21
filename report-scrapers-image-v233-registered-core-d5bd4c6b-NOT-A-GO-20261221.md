# Scrapers image v233 built and REGISTERED (PM, Exception 2): core d5bd4c6b. NOT A GO for any other step.

Ramon's words (PM session, 2026-12-21 `/ask-me`): core version "Current latest (d5bd4c6b) (Recommended)", and for the Massachusetts and Minnesota holds "build and register the new image with the fixes in it". The build and registration are the PM's standing permission (scraper image builds). Every OTHER step below needs Ramon's own words in the prod session.

## What went in
* Tag `v233` (digest `sha256:ec772c364ffce97282a82a9f9aae93275efb3555518691aa341e8fe02b4875b0`) and California `ca-v233` (digest `sha256:ec8699f5b58214f18109fa1766e2f7d0a6eefc5ee19db943f0a56840ce6204b2`), pushed to the scrapers repository; all image checks passed (core pin check, California loader and MariaDB checks).
* Core `d5bd4c6b91f46b5e2489b2b35946d72183fed9e1` (openstates-core main; v232 had `92b0695e`). It carries #355-#366, including #361 (the importer deletes only the chambers a run emitted, plus the `vote_events_fewer_than_stored` warning), #363 (sponsor-word map), #364/#365 (North Carolina same-chamber tie-break, opt-in per state, NC only), #366 (Alaska-only `(fld H)`/`(fld S)` version stage). No database change in the moved range.
* Scrapers `b9c38720d6a138522113343aecd49eb294f3164c` (scrapers main at build time; unchanged from v232) and ddp-open-states `77ffcb44160f8c68c976dabcdf3a09a9b68ea2c5`.

## Registered task-definition revisions
`ddp-scrapers:230`, `ddp-scrapers-db:157`, `ddp-scrapers-ca:120` (previous: `ddp-scrapers:229`, `-db:156`, `-ca:119`; previous image v232).

## What this changes NOW
The next Fargate task launched from these families runs v233: new core in the cloud loads and archives. **api-v3 and the EC2/Mac ddp-sync loader still run core `92b0695e` until they are rebuilt, so the core-pin drift check will FAIL until the core move is done.** The vote-delete exposure for Massachusetts and Minnesota is closed in the image; their schedule holds stay in place until the core move is complete (Ramon's order: broker release 12 [done] -> NH save + MA 3-scan save -> ddp-sync release 75a2c7f4 -> core move -> drift check -> hold release).

## NOT approved / not done
* No api-v3 rebuild, no ddp-sync rebuild, no scrape, load, recompute or hold release. Each needs Ramon's own words at prod.
* Next steps when he gives them: rebuild api-v3 (both copies) with `DDP_CORE_SHA=d5bd4c6b91f46b5e2489b2b35946d72183fed9e1`; rebuild ddp-sync with `DDP_CORE_SHA` the same and `DDP_SCRAPERS_SHA=b9c38720d6a138522113343aecd49eb294f3164c`; then `check-core-pin-drift.py --image ...ddp-scrapers:v233` must say OK.

## Rollback
Deregister the three revisions (needs Ramon's own go in the prod session):
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:230` (and `ddp-scrapers-db:157`, `ddp-scrapers-ca:120`). ECS then resolves to the previous active revisions (v232).
