# Scrapers image v186 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-13 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the NEXT launched task uses v186 (a scrape Ramon approved "on the newest image, v185 or later" will use v186 if it launches after this registration).

* **Image:** tag `v186` (digest `sha256:4f367924aa421407bb359d3cc9ba32d8935e4be16fec61612d42dce724c3c73c`), California image `ca-v186` (digest `sha256:59bac80db23c6f4028717abeaf6d145cf412fc4b9fad7b4da204eb1ef76cbffb`).
* **Task definitions:** `ddp-scrapers:183`, `ddp-scrapers-db:110`, `ddp-scrapers-ca:73`.
* **Scrapers code:** openstates-scrapers main `5b9169e5b8c293a735204eba93e885ee63c393dd` = v185's `16e3e62e` plus #557 (Colorado: only `bill|repass` roll calls are labelled passage; OPEN-1018/BROKER-662, merged `4081fb90`) and #558 (Kansas 2025-2026 session close 2026-04-10; OPEN-1576, merged `5b9169e5`). It carries the Colorado action order (#555), the Tennessee committee-passage label (#556), the D.C. veto-override fix (#552) and Illinois' 503 retry (#551).
* **ddp-open-states code in the image:** main `e321e236b24d6b09b17c2fd7e1f797ddcd58bc7f` (Mississippi's Speaker line #728 and the Indiana archive cookie gate #727 are in main: the manifest values reach the host only through a manifest pull).
* **Core:** `1a1f080dd12ae3976795e8618543c6fbaa317e38` = the core api-v3 and ddp-sync run since 05:22 (no drift). Core main is `904fd674` (adds New Hampshire's stage rule #292): NOT in this image and not live.
* **Checks at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line (all passed).
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:183`, `ddp-scrapers-db:110`, `ddp-scrapers-ca:73`.
* **Image-line gate for any run on it:** the first `scraper image:` line must show scrapers `5b9169e5` and core `1a1f080d` (v185's line reads `16e3e62e`: both are 'v185 or later' for the D.C. and Texas 90R scrapes Ramon approved).
* **It fixes no stored data by itself:** Colorado needs a manifest pull naming ddp-open-states >= `e321e236` and a 2026A re-scrape; Kansas's date needs a session re-import; each its own go from Ramon.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
