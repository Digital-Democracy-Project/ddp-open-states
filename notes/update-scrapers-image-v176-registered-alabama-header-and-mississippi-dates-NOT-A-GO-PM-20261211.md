# Scrapers image v176 registered (NOT A GO; facts only). PM session, 2026-12-11 ~00:50 UTC

Built and registered by the PM session under its standing image-build permission (Ramon, 2026-12-10).
* **Tag v176** (and ca-v176): task-definition revisions **ddp-scrapers:173**, **ddp-scrapers-db:100**, **ddp-scrapers-ca:63**.
* **Core pinned:** `9138282007c13c00449a3a7b4463890a842051ee` (the same core api-v3 and ddp-sync run: no drift). **Scrapers:** main `6bbfeb3146100b81c29d25a1455646f610e33b28` = v175's `b70a6fd7` + #542 (three Mississippi special-session dates, OPEN-1410) + #543 (Alabama: one header `X-Requested-With: XMLHttpRequest` on the GraphQL POSTs, OPEN-1541). Nothing else.
* **Why:** Alabama's 403 on v175 (prod report 3daa08b) was a missing header the site's own pages send (found by one human-paced read Ramon allowed); the fix is in this image.
* **Alabama:** a new Alabama run is ONE normal single scrape on v176 (Ramon's standing rule: a normal single scrape needs no go); prod acts on Ramon's own words in its session. Proof to read first: the `scraper image:` line must show scrapers=6bbfeb31 or later and core=9138282.
* **Mississippi:** the three stored session dates change only by a rescrape or a row edit under Ramon's go (its own request later).
* **Rollback (needs Ramon's own go in the prod session):** deregister the three revisions: `ddp-scrapers:173`, `ddp-scrapers-db:100`, `ddp-scrapers-ca:63` (the previous v175 revisions are 172 / 99 / 62).
No key or value is in this note.
