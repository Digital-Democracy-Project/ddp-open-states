# UPDATE (NOT A GO), written by the PM session: scrapers image v171 built and registered 2026-12-10 (PM image-build standing permission, HOUSE-RULES)

## What went in
* Tags `v171` (digest `sha256:78e4805ab4d7fd26862fc569a17d958ca8a154437d690f31d94f258696d1b82c`) and `ca-v171` (digest `sha256:a3a0f3ee979e486b6dc8535f1d2a76f584adc9743a67e27b9e6271c00d7344c4`).
* Task-definition revisions registered: `ddp-scrapers:168`, `ddp-scrapers-db:95`, `ddp-scrapers-ca:58` (previous: 167 / db 94 / ca 57 = v170).
* Core pinned: `DDP_CORE_REF=62698277e11350cd9cd820c8cc1ed4d06f0aab7c` (unchanged).
* Scrapers main at build time: `e27cae7d` (merged 19:22Z; carries #534 Louisiana labels, #535 Colorado dates, #536 Louisiana recorded verdict, and #537 Texas FTP folder-listing retry/reconnect, OPEN-1513). Deploy repo clone `f342aa8`. All image checks passed. No merge landed during the build.
## Rollback
`aws ecs deregister-task-definition` of those three revisions (ddp-scrapers:168, ddp-scrapers-db:95, ddp-scrapers-ca:58); needs Ramon's own go in the prod session. Any scrape launched from now on resolves the LATEST ACTIVE revision = v171 (so a Texas 90R task already running keeps its own image; its image line was scrapers 3e1b6a20 / core 62698277, v169).
## What this unlocks (separate requests/gos, none approved here)
The Texas rerun of session 892 (request by Website Upgrades, after a small probe), the Louisiana rescrape (named v170: v171 also satisfies its image-line gate scrapers 5fa7262a or later), Colorado's first scrape. NOT A GO.
