# Registered: scrapers image v148 (NOT A GO) - 2026-12-06. SUPERSEDES the v147 note (1336cda)

Built and registered by the PM session. NOT a go for any production step; it does not replace Ramon's own go note.

v147 was built from a checkout 19 commits behind main (missing #646, #647, WI/VT manifest entries). v148 is built from current main. Use v148, not v147.

- tag: v148 (California: ca-v148)
- task-definition revisions: ddp-scrapers:145, ddp-scrapers-db:72, ddp-scrapers-ca:35
- core: 6067154233a7adf76088cb1bfe4547783b12ba1d (openstates-core #247, OPEN-1343)
- scrapers commit at build time: 0bb1228fc19eaadd0f710461500e4a2403be50bb (main, includes #648)
- previous: v147 (ddp-scrapers:144, db:71, ca:34), registered earlier today, now superseded; v146 (143, 70, 33) before it
- rollback: aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:145 (and ddp-scrapers-db:72, ddp-scrapers-ca:35)

For the api-v3 and ddp-sync rebuild (only on Ramon's own go note): DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d and DDP_SCRAPERS_SHA=0bb1228fc19eaadd0f710461500e4a2403be50bb (NOT 3e202a94).
