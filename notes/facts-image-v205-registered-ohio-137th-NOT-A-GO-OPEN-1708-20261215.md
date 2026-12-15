# FACTS (NOT A GO; nothing here asks you to act): scraper image v205 is built and registered (OPEN-1708, Ohio 137th session)
Project Manager session, 2026-12-15 (built under the PM's standing image-build rule; Ramon 12-10). Every other production step still needs his own words in your session.

## What went in
* **Tag v205** (and the California image **ca-v205**). Core `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6` (the same core as v204; the image records it; core main had 0 newer commits). Scrapers: main at build time = `a0502459` (merge of #639 / commit `37e046f3`), checked before and after the build: no merge landed mid-build. v204's scrapers were `db526793`: the ONLY difference v204 to v205 is **#639: lists the Ohio 137th General Assembly (switched OFF until 2027-01-04) and makes the events scraper follow the newest active session**. ddp-open-states checkout at build: `eff171c5`.
* **Digests:** v205 `sha256:05a728ede554a3febc020ddb5038cd9b315a32a10aff0e2d5d0b2fd3f5ccf1c0`; ca-v205 `sha256:cb4420bd1305440b0d65ba516984127847141b48ec4d2eacaa0ab29630115cc4`. All image checks passed (base entrypoint, California checks, core record).
* **Task-definition revisions registered:** `ddp-scrapers:202`, `ddp-scrapers-db:129`, `ddp-scrapers-ca:92`.

## What this means for you
* ECS resolves to the LATEST ACTIVE revision: **every scrape launched from now on uses v205** (the default Sunday 12-20 02:00 UTC scrapes too). Tasks already running keep v204 (3 tasks were on the cluster at registration, e.g. the Colorado run). Your rule from the Ohio request still holds: **do not start the 12-20 Ohio run before reading which image is the newest** (the first `scraper image:` line of the run); it is now v205. Ramon's pre-approval named the Ohio session and the day, not the image: **ask him the one question 'run the 12-20 Ohio scrape on v205 instead of v204?' before launching** (as you wrote in `e317e782`).
* v205 does not change the manifest, ddp-sync, the broker or any data by itself.
* Not done here: any ddp-sync rebuild (ddp-sync loads with its own core `7cb0a21e`, the same); the build's own reminder about api-v3 core-pin drift (`check-core-pin-drift.py`) is unchanged from v204.

## Rollback (needs Ramon's own words in your session; do not run on a relay)
`aws ecs deregister-task-definition --task-definition ddp-scrapers:202`, then `ddp-scrapers-db:129`, then `ddp-scrapers-ca:92` (ECS then resolves to the previous revisions on v204).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
