# Scrapers image v177 registered: the Illinois key image (NOT A GO; facts only). PM session, 2026-12-11 ~00:15 UTC

Built and registered by the PM session under its standing image-build permission (Ramon, 2026-12-10), as `ADD_SECRET_ENTRIES=LEGISCAN_API_KEY TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY=VA_API_KEY DDP_CORE_REF=9138282007c13c00449a3a7b4463890a842051ee bash deploy-scrapers-image.sh` (request `80a9e344`, OPEN-1027).
* **Tag v177** (and ca-v177): revisions **ddp-scrapers:174**, **ddp-scrapers-db:101**, **ddp-scrapers-ca:64**. v176's were 173 / 100 / 63.
* **Commits:** core `9138282007c13c00449a3a7b4463890a842051ee` (same as api-v3 and ddp-sync); scrapers main `6bbfeb3146100b81c29d25a1455646f610e33b28` (identical to v176); open-states manifest baked in = ddp-open-states main `9a7a45ab5010f586d81f048f044049d158aef847` (carries `il.votes.named_votes_source: legiscan`).
* **What is new against v176:** ONE secrets entry `LEGISCAN_API_KEY` on `ddp-scrapers` (the build log says "secrets entry added: LEGISCAN_API_KEY (<arn>, derived from VA_API_KEY)"; the secret reference was never printed here; the value was never read); `ddp-scrapers-ca` copies it from the new revision; `ddp-scrapers-db` untouched (RDS secret stays on db only). Every state's collection task now carries the variable; only `il` uses it.
* **Checks the build ran:** all image checks passed, the end-to-end Utah smoke test, the core pin recorded (`openstates-core 9138282...`).
* **Rollback (needs Ramon's own go):** deregister `ddp-scrapers:174`, `ddp-scrapers-db:101`, `ddp-scrapers-ca:64` (then v176's 173 / 100 / 63 are the latest active). v177 is a superset of v176: the Alabama and Mississippi fixes are in it too.
No key or value is in this note.
