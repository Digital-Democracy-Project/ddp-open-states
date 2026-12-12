# NOT A GO (facts): scrapers image v191 built and registered by the PM session (standing build authority, HOUSE-RULES). 2026-12-12 ~17:05 UTC host clock

**Nothing is asked of the prod agent by this note.** It says what changed so the next scrape's image is known.

## What went in
* **Core: `446a3bc76e5788bffeb998f1fe810ef64c2f1af2`** (core main: carries #301, Vermont resolution adoptions labelled; v190 carried `868da7a4`).
* **Scrapers: `f48f6c62a9d801ceebe99b2913ff683a1a51c4bf`** (scrapers main: carries #589 and #590 California, #591 D.C. veto override, #592 Ohio concurrence/refusal/line-item, #593 Connecticut resolutions, #594 New Hampshire Senate votes; v190 carried `dc1175db`).
* ddp-open-states main `b9281fe2` (the build script). The script's own checks passed (imports, smoke test, California image checks).

## Registered
* Image `ddp-scrapers:v191` digest `sha256:174d88f79a1a09f3f6b40e9ce6b500e69bd5923756ec16dbef93b1a5477a9252`; California `ca-v191` digest `sha256:6f31fc0f56729c1638559c8cd82ac4b3f9564794d536b177e4f557f86d7aca5e`.
* Task definitions: **`ddp-scrapers:188`**, **`ddp-scrapers-db:115`**, **`ddp-scrapers-ca:78`** (were 187 / 114 / 77 on v190). **The next task ddp-sync launches uses v191.** Two tasks that were already running (the New York and Massachusetts runs) stay on v190.

## Not done (needs Ramon's own words in the prod session)
* No scrape was started; no re-scrape of Vermont, Ohio, California, D.C., Connecticut or New Hampshire has been asked.
* **api-v3 and ddp-sync still run core `868da7a4`**, so the core drift check against v191 fails until both are rebuilt on `446a3bc7` (a prod step, Ramon's go). Vermont's resolution label (core #301) only takes effect at load after that rebuild.

## Rollback
Deregister the three revisions (the previous ones, 187 / 114 / 77, stay active and become the latest again); doing it needs Ramon's own go in the prod session:
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:188` (and `ddp-scrapers-db:115`, `ddp-scrapers-ca:78`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
