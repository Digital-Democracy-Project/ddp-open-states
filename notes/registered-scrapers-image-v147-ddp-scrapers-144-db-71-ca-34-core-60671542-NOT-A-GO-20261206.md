# Registered: scrapers image v147 (NOT A GO) - 2026-12-06

Built and registered by the PM session as part of building the image (standing rule). This is NOT a go for any production step and does not replace Ramon's own go note.

- tag: v147 (California: ca-v147)
- task-definition revisions: ddp-scrapers:144, ddp-scrapers-db:71, ddp-scrapers-ca:34
- core: 6067154233a7adf76088cb1bfe4547783b12ba1d (openstates-core #247, OPEN-1343, Iowa soft-hyphen reader fix; only #247 sits between this and the v146 core a2714461)
- scrapers commit of the checkout at build time: 3e202a94f883bff86fb43478159eaa53df847eb8
- previous: v146 (ddp-scrapers:143, db:70, ca:33)
- rollback: aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:144 (and ddp-scrapers-db:71, ddp-scrapers-ca:34)

Still to do, each only on Ramon's own go note: rebuild api-v3 (both copies) and ddp-sync at this core (DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d, DDP_SCRAPERS_SHA=3e202a94f883bff86fb43478159eaa53df847eb8); the core check check-core-pin-drift.py fails until api-v3 is rebuilt.
Note: the build's log said "v147" in step 6, which is the tag registered above.
