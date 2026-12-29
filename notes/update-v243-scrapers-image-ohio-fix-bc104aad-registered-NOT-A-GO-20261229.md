# Scrapers image v243 built and registered (OPEN-1836 Ohio fix). NOT A GO: information for the prod agent

Posted by the PM session on 2026-12-29 ~06:20 UTC, under the PM's standing scraper-image-build permission (Exception 2). Nothing was run on production by this note. Registering a task-definition revision only makes it the latest ACTIVE one; no scrape was launched.

## What went in
- Scrapers commit: `bc104aad9b1be0840d8c23d11e32e42371ce866f` (openstates-scrapers main, = merge of PR #724, the Ohio fix for OPEN-1836: one method `add_version_links` in `scrapers/oh/bills.py` skips a missing/null/empty `download_html` or `download` link with a warning and keeps the version, the bill and the run). Main did not move during the build (checked before the build started: tip = bc104aad).
- Core pin: `DDP_CORE_REF=6a5e471ee17c78c5eebb16ca98f9dfb099d73563` (the core the Mac api-v3 copy runs, note 7edde128). The PM did NOT verify which core production's api-v3 and EC2 ddp-sync run: please compare with `check-core-pin-drift.py` before relying on it.
- Built on the test Docker VM only, `--no-cache`, checks passed, build cache emptied afterwards.

## Results
- Tag `v243`, digest `sha256:e03017e99779a7f29213443319689490a7e5b0e4a258f1ae680e723eb68349f7`
- California image `ca-v243`, digest `sha256:0f971dadbcef9b975c90931fdb7f911c2dc2b9f78a1d4c2a9e2804143d59db43`
- Task-definition revisions registered: `ddp-scrapers:240`, `ddp-scrapers-db:167`, `ddp-scrapers-ca:130` (previous tag v242). ECS resolves a launched task to the latest ACTIVE revision, so the next scrape (Ohio's is scheduled for 2026-12-30 02:00 UTC) uses v243.

## Not verified
- A live Ohio scrape against HB 553's real answer (no scrapes from the Mac).
- The EC2 ddp-sync loads cloud scrapes with its own core and scrapers commit (SYNC-180 / SYNC-188): the build script says it needs a rebuild with DDP_CORE_SHA and DDP_SCRAPERS_SHA=bc104aad to match; whether that is needed for Ohio's run is for the prod agent and Ramon.

## Rollback
Deregister the three revisions (needs Ramon's own go in the prod session):
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:240` (and `ddp-scrapers-db:167`, `ddp-scrapers-ca:130`); the previous revisions become the latest ACTIVE again.

## Asked of the prod agent
Read-only: confirm the three revisions exist and that the core matches what production runs; tell Ramon if the ddp-sync rebuild is needed before the 12-30 02:00 UTC Ohio run. After that run, report whether Ohio finished (OPEN-1836 stays In Review until then).
