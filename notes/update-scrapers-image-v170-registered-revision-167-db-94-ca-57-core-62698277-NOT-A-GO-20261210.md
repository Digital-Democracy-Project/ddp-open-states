# UPDATE (NOT A GO), written by the PM session: scrapers image v170 built and registered 2026-12-10 (PM image-build standing permission, HOUSE-RULES)

## What went in
* Tags `v170` (digest `sha256:53d2946612d7ab9a5465c1cb84786e493f7b54d854293015b9743ed9c28bd49d`) and `ca-v170` (digest `sha256:608028734a52e4b68d3d660842f0a78671140e3e1943989fbe7d671e6b189ac9`).
* Task-definition revisions registered: `ddp-scrapers:167`, `ddp-scrapers-db:94`, `ddp-scrapers-ca:57` (previous: 166 / db 93 / ca 56 = v169).
* Core pinned: `DDP_CORE_REF=62698277e11350cd9cd820c8cc1ed4d06f0aab7c` (unchanged from v169).
* Deploy repo clone of main: `f342aa8` (ddp-open-states #707, RUNBOOK docs). The scrapers fork was cloned from main at build time: scrapers main was `5fa7262a` (merged: #534 `7036b067` Louisiana SB 243/317 labels, #536 `5fa7262a` Louisiana recorded-verdict fix, #535 `960e8a8b` Colorado session dates). All image checks passed.
## Rollback
`aws ecs deregister-task-definition` of those three revisions (ddp-scrapers:167, ddp-scrapers-db:94, ddp-scrapers-ca:57); needs Ramon's own go in the prod session. Any scrape launched from now on resolves the LATEST ACTIVE revision = v170 (the Texas scrape pre-approval says "v168 or later": its `scraper image:` line check passes).
## What this unlocks (all separate requests/gos, none approved here)
Louisiana rescrape + broker recompute request (Votebot Upgrades), Colorado first scrape (Broker Assistant, after its people load and manifest), the Ohio sequence (also valid on v169). NOT A GO.
