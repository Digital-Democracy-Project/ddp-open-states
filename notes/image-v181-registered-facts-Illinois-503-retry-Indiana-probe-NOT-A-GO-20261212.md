# Scrapers image v181 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-12 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the next launched task uses v181.

* **Image:** tag `v181` (digest `sha256:7c5700400704097892ac48b807782f7c89514279347bccd5bacdee36649bce20`), California image `ca-v181` (digest `sha256:85b8d1e15dec2b766707071cfbd3d04ea98803eda0d383557178603ef691e194`).
* **Task definitions:** `ddp-scrapers:178`, `ddp-scrapers-db:105`, `ddp-scrapers-ca:68`.
* **Scrapers code:** openstates-scrapers main `402a20c655158d2ab7fc289a37ed6cd0537856b7` (carries everything in v180 plus #551, the Illinois wait-out-a-503 retry).
* **ddp-open-states code in the image:** main `662c2fba9174478200102946049b7f7668a1c29d` (carries #723: the `--browser-pages` probe records the page load's status, type, size, first bytes and the request headers it sent, and saves a PDF answer raw; `--also-host iga.in.gov` is a flag, no code).
* **Core:** `9138282007c13c00449a3a7b4463890a842051ee` (the core prod already runs; the newer core main `094d0a31` with #284/#287/#288/#289-era changes is NOT in this image on purpose).
* **Checks that passed at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line; the core-drift check against api-v3 fails by design until both api-v3 copies are rebuilt on this core.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:178`, `ddp-scrapers-db:105`, `ddp-scrapers-ca:68`.
* **Image-line gate for any run on it:** the first `scraper image:` line must show scrapers `402a20c6` and core `9138282`.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
