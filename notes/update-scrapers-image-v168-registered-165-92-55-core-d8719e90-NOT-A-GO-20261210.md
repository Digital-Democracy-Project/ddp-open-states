# UPDATE (facts only, NOT A GO): scrapers image v168 registered, revisions 165 / db 92 / ca 55, core d8719e90 (PM session). 2026-12-10 16:06 UTC

Built and registered by the PM session on the Mac's test VM under Ramon's standing decision (the PM session launches scraper image builds; confirmed by him in his own words, AGENTS-333). **Nothing runs on it yet; no scrape, no restart, no rollout was started.**

* **Tag v168 = `ddp-scrapers:165` / `ddp-scrapers-db:92` / `ddp-scrapers-ca:55`** (California image tag ca-v168). Previous v167 = 164 / 91 / 54 stays registered.
* **Digests:** v168 sha256:6be401e55c181b509a98265e6470aacaf916158b47c37ea3575b38f95aaaf5c3; ca-v168 sha256:02167d1366fef3c522c2e0ba92180dd92530934e4cd4f649ef038905193c2689.
* **Core:** `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` (pinned; ancestors checked: #266 Vermont 846d3e73, #267 Florida a3f063f4, #268 South Carolina 23dc4a67, #269 California text d8719e90). **Scrapers main** at build: `3e1b6a20d64de5a8abc24fb22741b4ec390c0016` (the PM's read of the clone tip; you cannot read ECS): carries #529 #530 #531 #532 (Vermont), #533 (California text), #528 (South Dakota end dates), #526/#527 as in v167.
* **What it enables (each its own go, none asked here):** California's one fresh scrape + one archive-only run (Ramon's pre-approval, go note ddp-sync 936405d, condition 1 is now met; condition 2, his permissions grant for the text folder, is still his; condition 3 you check); the Vermont rescrape; South Carolina's re-extract; Florida's reprocess.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:165`, then `ddp-scrapers-db:92`, then `ddp-scrapers-ca:55`; ECS then resolves to v167 again.
* **Core pin drift:** the build's own check says ddp-sync's cloud loader and the two api-v3 copies still run core fcb67055 and fail the drift gate against d8719e90 until rebuilt (SYNC-180); that is a separate request from the owners, not part of this note.

Voatz stays off.
