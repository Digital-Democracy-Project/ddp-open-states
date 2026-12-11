# Scrapers image v180 BUILT AND REGISTERED (facts only; NOT A GO), 2026-12-11 (PM session)

Built on the test VM by the PM session (standing image-build permission, 12-10); nothing is live until a task launches on it; ECS resolves to the latest active revision, so the next launched task uses v180.

* **Image:** tag `v180` (digest `sha256:fc3338fdcfccb52c7859a90ba395d7a16fbafa29f83c5614dd13fbaeddf3a91f`), California image `ca-v180` (digest `sha256:0568ed608710045b6a3d48e6837bfb1739250efdb28b179b9590bac7b7d113ca`).
* **Task definitions:** `ddp-scrapers:177`, `ddp-scrapers-db:104`, `ddp-scrapers-ca:67`.
* **Scrapers code:** openstates-scrapers main `ecd68b48b5f91c866c3e13abfd565cd24363379c` (cloned at build; main did not move during the build): carries #546 (California consent votes), #547 (D.C. API key read lazily; the load task needs no key), #548 and #549 (California labels), #550 (Alabama new query format), plus everything in v179 (`384a293e`).
* **Core:** `9138282007c13c00449a3a7b4463890a842051ee` (the core prod already runs; no core riders: the Vermont, Connecticut and #288 core changes are NOT in this image).
* **Not in it:** Illinois 503 retry (#551, merged separately later), the Indiana probe change.
* **Checks that passed at build:** imports, one Utah bill through the real scrape path, the California image checks, the core record line. The core-drift check against api-v3 fails by design until both api-v3 copies are rebuilt on this core.
* **Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:177`, `ddp-scrapers-db:104`, `ddp-scrapers-ca:67`.
* **Image-line gate for any run on it:** first `scraper image:` line must show scrapers `ecd68b48` and core `9138282`.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
