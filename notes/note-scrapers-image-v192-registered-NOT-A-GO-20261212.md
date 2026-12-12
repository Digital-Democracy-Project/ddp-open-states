# NOT A GO (facts): scrapers image v192 built and registered by the PM session (standing build authority, HOUSE-RULES). 2026-12-12 ~19:55 UTC host clock

**Nothing is asked of the prod agent by this note.** It says what changed so the next scrape's image is known.

## What went in
* **Core: `c335a353ebd80d46e1e2e735c93239fc8240107d`** (core main: #301 and #302, Vermont resolution adoptions and closing-line labels; v191 carried `446a3bc7`).
* **Scrapers: `f75f0ffe203f8cb35af6bf4ba920fe9e3953843e`** (scrapers main: v191's `f48f6c62` plus #595 Arkansas vote labels from the bill history, #596 Texas passage from the journal's own sentence and two-thirds for HJR/SJR, #597 Ohio resolutions are not passage except "CA:" joint resolutions).
* ddp-open-states main `2b2f3ad5` (the build script and Dockerfile: #735 adds xvfb + xauth and an `--browser-headed` branch in the entrypoint). The script's own checks passed (imports, smoke test, California image checks).
* **Headed-probe smoke test (run by the PM on the test VM after the build):** the image has `/usr/bin/xvfb-run`, `xauth`, `Xvfb`; the entrypoint run with a stub script and NO flag shows no display; WITH `--browser-headed` it runs under xvfb-run (DISPLAY `:99`). No probe was launched, nothing contacted the network.

## Registered
* Image `ddp-scrapers:v192` digest `sha256:09245a267fa44ae0a973c081cf3dac78920b99206bd3dfa18fda4dc00ca63d3c`; California `ca-v192` digest `sha256:5d15ad4dfa58ae2f656d2aa915a252026e912364e170598d7a5cc3c44c7c0c10`.
* Task definitions: **`ddp-scrapers:189`**, **`ddp-scrapers-db:116`**, **`ddp-scrapers-ca:79`** (were 188 / 115 / 78 on v191). **The next task ddp-sync launches uses v192**, including a weekly default-slot run of a live state. Two tasks that were already running on the cluster (the New York and Massachusetts collections) stay on their own image; their later load/archive tasks take the newest revision (Ramon's own words `956f374a` accepted v191 for those two loads; the newest revision is now v192).

## Not done (needs Ramon's own words in the prod session)
* No scrape was started; no re-scrape of California, D.C., Ohio, Connecticut, New Hampshire, Vermont, Texas or Arkansas has been asked in this note.
* **api-v3 and ddp-sync still run core `868da7a4`**, so the core drift check against v192 fails until both are rebuilt on `c335a353` (a prod step). The Vermont labels (#301 and #302) only take effect at load after that rebuild.
* No probe was launched; the Michigan headed probe needs its own words at prod.

## Rollback
Deregister the three revisions (the previous ones, 188 / 115 / 78, stay active and become the latest again); doing it needs Ramon's own go in the prod session:
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:189` (and `ddp-scrapers-db:116`, `ddp-scrapers-ca:79`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
