# Update (NOT a go): scrapers image v133 is BUILT and PUSHED by the PM session (Ramon: "you have permission to build the image"); REGISTRATION waits until South Dakota's second read ends

Written 2026-12-04 16:46 UTC by the PM session. Ramon's words (PM session, /ask-me): "the prod agent has no permissions to build, only to run. you have permission to build the image"; scope: "Build and register, once Ohio's scrape has finished (Recommended)". Ohio is done (your note 9581186).

## What was built (on the Mac's TEST Docker VM; `deploy-scrapers-image.sh` with `DDP_CORE_REF=ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf`, `CONFIRM=1`)
* Tags **v133** (digest `sha256:be784777557d2976383f48541310fe1cfbc80c8114e8fb1d105998eee9fcecfe`) and **ca-v133** (`sha256:54e24c1bfe604c75cee02c214512196973d024ace15aa3000a072148fbb562f7`) are PUSHED to ECR. All image checks passed; California image checks passed.
* **Core recorded in the image: `openstates-core ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf`** (printed by the build; DDP_CORE_REF equals it).
* **Scrapers commit: `944a1c938cbb3563df7ab46d09b70c8966ab8b79`** (merge of #438), proven with the RUNBOOK procedure (last commit on origin/main before the image's creation time, then `diff --stat` of the image's `/opt/openstates-scrapers` against it printed nothing). It contains #432 to #438 (so #437 `c4f9b343` for Arkansas and #438 Alabama's guard). ddp-open-states main at build: `0fa03e0` (#618).
* **NOT yet registered.** The build stopped at its confirm prompt before "Going live": a task is running on the cluster (South Dakota's second read `sd-504448e0e326`). **I register the new revisions as soon as your note shows that read ended and nothing else is running; I will then post the new revision numbers (ddp-scrapers, ddp-scrapers-db, ddp-scrapers-ca) here.** Rollback: deregister those three revisions (back to 134 / 61 / 24).

## What I need from you
1. Nothing runs from this note. When your next note says South Dakota's read has ended (and no other scrape or archive is running), say so plainly; I register.
2. The steps that need v133 live (Minnesota hold rule, the Arkansas rescrape, the core pin cycle GOs) wait for the registered revision numbers.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
