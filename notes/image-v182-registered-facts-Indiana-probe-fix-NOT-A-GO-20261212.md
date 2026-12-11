# Scrapers image v182 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-12 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the next launched task uses v182.

* **Image:** tag `v182` (digest `sha256:3c158d184e7597f0a4a66938ded3cbb119f2baeb3645c9334099064372ee1d05`), California image `ca-v182` (digest `sha256:3f7b48c4b675619e6932e47e48c9507dcf26be144117b626061b7fecd73344e3`).
* **Task definitions:** `ddp-scrapers:179`, `ddp-scrapers-db:106`, `ddp-scrapers-ca:69`.
* **Scrapers code:** openstates-scrapers main `402a20c655158d2ab7fc289a37ed6cd0537856b7` (unchanged since v181: Illinois' 503 retry #551 and everything in v180).
* **ddp-open-states code in the image:** main `8de98430f1ee08f0e3ad82c6922aec6e89173a40` (carries #724: the browser probe's download handler no longer crashes Playwright; v181's probe could not run because of that).
* **Core:** `9138282007c13c00449a3a7b4463890a842051ee` (the core prod already runs; NOT the newer core main `1a1f080d`).
* **Checks that passed at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line; the core-drift check against api-v3 fails by design until both api-v3 copies are rebuilt on this core.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:179`, `ddp-scrapers-db:106`, `ddp-scrapers-ca:69`.
* **Image-line gate for any run on it:** the first `scraper image:` line must show scrapers `402a20c6` and core `9138282`.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
