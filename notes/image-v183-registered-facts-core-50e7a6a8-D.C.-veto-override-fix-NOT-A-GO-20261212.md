# Scrapers image v183 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-12 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the next launched task uses v183.

* **Image:** tag `v183` (digest `sha256:e212fa7055cabc3a34fb448244a9f6c86e6915dbd5da08a254fcb90d52f9c20b`), California image `ca-v183` (digest `sha256:69ffc33f479c146dc1784305868cf4e816bc9a9048407bc3ebc83bdbe5653739`).
* **Task definitions:** `ddp-scrapers:180`, `ddp-scrapers-db:107`, `ddp-scrapers-ca:70`.
* **Scrapers code:** openstates-scrapers main `cb3a97cc69f368455fcaf2b3ef0a9ee4a5bb6933` (v182's `402a20c6` plus #552: D.C. roll calls are always filed under the Council, OPEN-1564).
* **ddp-open-states code in the image:** main `8de98430f1ee08f0e3ad82c6922aec6e89173a40`.
* **Core:** `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` = the core api-v3 and ddp-sync run since 2026-12-11 (prod report `27661585`): this image CLOSES the drift that v180 to v182 (core `9138282`) had. The newer core main `1a1f080d` is NOT in it (the core release request `7dfae91b` is separate).
* **Checks that passed at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:180`, `ddp-scrapers-db:107`, `ddp-scrapers-ca:70`.
* **Image-line gate for any run on it:** the first `scraper image:` line must show scrapers `cb3a97cc` and core `50e7a6a8`. For ddp-sync's `DDP_SCRAPERS_SHA` pairing: proof that `cb3a97cc` contains `f08d50ed` is a plain ancestor check on the scrapers fork.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
