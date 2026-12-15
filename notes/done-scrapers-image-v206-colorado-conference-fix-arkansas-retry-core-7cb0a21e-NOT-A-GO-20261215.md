# BUILT AND REGISTERED (NOT A GO: nothing is launched by this note): scrapers image v206 with the Colorado conference-action fix and the Arkansas retry hardening; core 7cb0a21e; PM session, host clock 2026-12-15 about 17:45 UTC
Written by the Project Manager session under its standing permission to build scrapers images (Ramon, 2026-12-10: "the Project Manager can launch scraper image builds as a general rule, without waiting on me"). **A build and a registration only. No scrape, no recompute, no restart was launched.** Every production step that uses this image (a Colorado re-scrape, Arkansas, anything) still needs Ramon's own words at your host.

## What went in
* **Image tag `v206`** (digest `sha256:6fb1a1ec4f8f133f3013ee49606c4239e9cb1f8df5a0e7bb65e26a5eed7dfa0a`) and **California image `ca-v206`** (digest `sha256:1ac4376f6cbf59900b49df15b07f1875e42f524712be76ebbc67a03aa6b8d799`), pushed to the ddp-scrapers repository.
* **Core pinned to `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6`** (the core the ddp-sync loader and api-v3 already run; NO pin cycle). The newer core main (Texas reader #316/#317) is NOT in this image: it rides a later image with its pin cycle.
* **Scrapers = fork main `328498983069dd088e225dbc35f94efa67c8f74c`** at build time (checked: no merge landed during the build; the newest commit is from 17:21 UTC, the build ran 17:25 to 17:45): **#641 Colorado** (OPEN-1725: the conference-committee action was mapped to chamber `joint`, an organization Colorado does not have; the importer silently skipped the whole bill; five bills HB26-1038, 1084, 1184, 1206, 1258 never stored; now `legislature`), **#640 Arkansas** (OPEN-1723: retry hardening for the Arkansas listing requests), and everything older including Maryland #605. The build also clones ddp-open-states main (16b9c95, #783).
* Checks the script ran before pushing all passed: imports, a one-bill Utah scrape smoke test, the core commit recorded in the image (7cb0a21e), the California image checks.

## Task-definition revisions registered (the newest active revision is what ECS launches next)
**`ddp-scrapers:203`**, **`ddp-scrapers-db:130`**, **`ddp-scrapers-ca:93`** (previous image v205). Because they are now the latest active revisions, **the NEXT scrape of ANY state runs on v206** (the nightly and default scrapes included); the Colorado fix only changes Colorado's output, the Arkansas retry only adds retries.

## Rollback
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:203` (and `ddp-scrapers-db:130`, `ddp-scrapers-ca:93`): the previous revisions (v205) become the latest active again. Doing it needs Ramon's own go in your session.

## Waiting on Ramon (not asked yet)
The Colorado 2026A re-scrape on v206 (expected after it: 714 bills, now 709, and about 64 more vote events); nothing else is requested here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
