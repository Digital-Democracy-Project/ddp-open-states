# Scrapers image v184 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-13 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the next launched task uses v184.

* **Image:** tag `v184` (digest `sha256:dc4f6486de047e3e505ce488a9e0b8988bb2da96ac2d54a6e406ff0fbfd321af`), California image `ca-v184` (digest `sha256:5965dc32241190032a6d88ff002ee0502b5fdaecc77ae9b3cd3312f3cb09afe4`).
* **Task definitions:** `ddp-scrapers:181`, `ddp-scrapers-db:108`, `ddp-scrapers-ca:71`.
* **Scrapers code:** openstates-scrapers main `75c5469a567144f94693abf3ed581bbade0bcc56` (v183's `cb3a97cc` plus #553: Colorado drops the 'Vacant' row and resolves the Senate President's own roll-call row; #554: Colorado conference-committee and joint-committee roll calls are filed under the legislature; OPEN-1565).
* **ddp-open-states code in the image:** main `4af9e9bc77ed14583ad176076f449af9dc239fcc` (#725: the manifest value `co.votes.senate_president_by_session` is NOT read from the image: it reaches the host only through a manifest pull).
* **Core:** `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` = the core api-v3 and ddp-sync run (no drift). The newer core main `1a1f080d` is NOT in it.
* **Checks that passed at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:181`, `ddp-scrapers-db:108`, `ddp-scrapers-ca:71`.
* **Image-line gate for any run on it:** the first `scraper image:` line must show scrapers `75c5469a` and core `50e7a6a8`. DDP_SCRAPERS_SHA pairing: `75c5469a` contains `f08d50ed` (plain ancestor check on the scrapers fork).
* **What it does NOT do by itself:** it does not fix Colorado's stored data: that needs a manifest pull naming ddp-open-states >= `4af9e9bc` and a Colorado 2026A re-scrape, each its own go from Ramon (not requested).
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
