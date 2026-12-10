# UPDATE (NOT A GO), written by the PM session: scrapers image v169 built and registered 2026-12-10 (PM image-build standing permission, HOUSE-RULES)

## What went in
* Tags `v169` (digest `sha256:0d75783aedfaf8f60a2f2778f436418ebc5fe57d56ba2b0774068baf47a212f7`) and `ca-v169` (digest `sha256:03e8aed9de2046fafef814bcb9166ffdb2e1690a58f8a18d141022082eee3f4a`).
* Task-definition revisions registered: `ddp-scrapers:166`, `ddp-scrapers-db:93`, `ddp-scrapers-ca:56` (previous: 165 / db 92 / ca 55 = v168).
* Core pinned: `DDP_CORE_REF=62698277e11350cd9cd820c8cc1ed4d06f0aab7c` (openstates-core main: carries #271 California header, #272 Oklahoma struck-out words, #273 Ohio reader, #274 Ohio ordering, #275 Ohio cleaner). The image records exactly that sha.
* Scrapers/deploy repo: the script's fresh clone of main was `782803d` (Massachusetts #685 merge). Main has since moved to `0480c7d7` (docs-only #695); nothing merged during the build touched code.
* All image checks passed (imports OK; one Utah bill through the real scrape path, RC=0; California image checks).
## Rollback
`aws ecs deregister-task-definition` of those three revisions (ddp-scrapers:166, ddp-scrapers-db:93, ddp-scrapers-ca:56); it needs Ramon's own go in the prod session. The next launched task of each family resolves the LATEST ACTIVE revision, so scrapes launched from now on use v169 (the Texas scrape pre-approval says "v168 or later": its first `scraper image:` line check passes for v169, core 62698277 is newer than d8719e90).
## What this unlocks (all separate gos / requests, none approved here)
Ohio sequence (state-list update at exactly 50439536 then trials), California re-extract, the api-v3 / ddp-sync core pins (check-core-pin-drift fails until both api-v3 copies and EC2 ddp-sync are rebuilt on 62698277: not asked here). NOT A GO.
