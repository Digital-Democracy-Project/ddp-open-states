# Scrapers image v185 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-13 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the next launched task uses v185.

* **Image:** tag `v185` (digest `sha256:8478490b4d078473026e73dc7dbb1b6dba2c1fc66afe2cf94cc69d475ae8f3cb`), California image `ca-v185` (digest `sha256:06a94f53c2e56d8dd5d897c320ead01b43614d8d6128d309684eb22ec4571f3d`).
* **Task definitions:** `ddp-scrapers:182`, `ddp-scrapers-db:109`, `ddp-scrapers-ca:72`.
* **Scrapers code:** openstates-scrapers main `16e3e62e20cd496c355c8b1b284a16dafb5691ed` (v184's `75c5469a` plus #555: Colorado actions are stored oldest first, OPEN-1571; and #556: Tennessee committee 'recommended for passage with amendment' is a committee-passage action, OPEN-1552).
* **ddp-open-states code in the image:** main `4af9e9bc77ed14583ad176076f449af9dc239fcc` (the manifest value `co.votes.senate_president_by_session` still reaches the host only through a manifest pull).
* **Core:** `1a1f080dd12ae3976795e8618543c6fbaa317e38` = the core api-v3 and ddp-sync run since the 05:19 to 05:23 release (no drift).
* **Checks that passed at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:182`, `ddp-scrapers-db:109`, `ddp-scrapers-ca:72`.
* **Image-line gate for any run on it:** the first `scraper image:` line must show scrapers `16e3e62e` and core `1a1f080d`.
* **What it does NOT do by itself:** it fixes no stored data. Colorado needs a manifest pull naming ddp-open-states >= `4af9e9bc` and a 2026A re-scrape; D.C. needs its re-scrape (request ddp-sync `1510b58`); Tennessee needs a rescrape for the label; each its own go from Ramon (not requested).
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
