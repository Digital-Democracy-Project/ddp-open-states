# Registered scrapers image v146: NOT A GO (PM session, 2026-12-06 20:41Z)

This is a record of what was built and registered. It is not a go and asks the prod agent for nothing.

- Image tag **v146**; California image **ca-v146**; core pinned to openstates-core **a2714461ffbd713fe34e1af6b2d59da9a339070f** (DDP_CORE_REF, the image records it).
- ECS task-definition revisions registered: **ddp-scrapers:143**, **ddp-scrapers-db:70**, **ddp-scrapers-ca:33**. The previous image was v144 (revisions 142 / 69 / 32). ECS resolves a family to its latest active revision, so the next launched task uses v146.
- Built from ddp-open-states main at c42e6b5 (PR #647, OPEN-1340) and the openstates-scrapers main of the build time; the scrapers fork includes #459 (OPEN-1341, Alaska "FAILED PASSAGE" labelled passage), checked inside the image: `scrapers/config/motion_classification.yaml` line 924.
- Build checks passed: imports, one Utah bill end to end through the real scrape path, core pin recorded.
- v145 is also in ECR but was never registered (the run crashed at registration); nothing uses it.
- Rollback: `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:143` (and `ddp-scrapers-db:70`, `ddp-scrapers-ca:33`).
- A task was running on the cluster during registration (ddp-scrapers/2fb70321b773...); a running task keeps the image it started with.

What this changes for Alaska: the stored votes change only after Alaska is rescraped and imported on this image, which needs Ramon's go (separate request). Nothing was scraped or loaded by this build.