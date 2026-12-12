# NOT A GO (PM, standing authority to build scraper images): scrapers image v190 is built and registered

Nothing here asks the prod agent to do anything; it records what went in so a later request can name it. **Heads-up for runs in flight:** ECS resolves a family to its LATEST ACTIVE revision, so every task launched from now on (collection, load, archive) uses v190 unless a request names another revision; three `ddp-scrapers` tasks were already running when v190 registered (they keep their image).

* **Tag `v190`** digest `sha256:e86f3d8c759d1e8187205d7103b29025e6f463abfbfdfe045b41c8aab23f0ebd`; **`ca-v190`** digest `sha256:d78156ee0ea06ee6c621b7906ea001d870297827e14ef35d09bf097dbee8047c`.
* **Task-definition revisions:** `ddp-scrapers:187` (previous 186 = v189), `ddp-scrapers-db:114` (previous 113), `ddp-scrapers-ca:77` (previous 76).
* **Core (pinned, 40 characters):** `868da7a4a2cfbc6747a17aa7ec97546688d5e0eb` (openstates-core main: adds Illinois' Introduced-paper header cleaner #299 and Kansas' version order #300 on top of v189's core `5618d1fa`).
* **Scrapers (main at build time):** `dc1175db706cacd4514f6cd27c486f7855887df2` = v189's `14981651` plus: Kansas #580, New Hampshire #576/#579/#583, Texas #577, Tennessee #581, New York #582, Vermont #584, D.C. #578, Montana #587, Indiana's resolution gate #586, Connecticut's FTP retry #585 and fail-fast preflight #588, Minnesota/Missouri fixes already in v188/v189.
* **ddp-open-states** (the manifest and deploy scripts used for the build): `b9281fe2534389b3e87f9c823fbceb70d67512d6`.
* **Build checks passed:** entrypoint, California loader and scraper import, packaged MariaDB as the unprivileged user (grants + MySQLdb over TCP), base entrypoint present.
* **Not done / for Ramon's own words in the prod session (each separate):** nothing in this note is a go. The api-v3 copies and EC2 ddp-sync (core pin `DDP_CORE_SHA=868da7a4...`, `DDP_SCRAPERS_SHA=dc1175db...`) are NOT rebuilt: `check-core-pin-drift.py --image ...:v190` fails until they are (a prod step on his go). The Mac development api-v3 is on core `5618d1fa` (v189).
* **Rollback:** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:187` (and `ddp-scrapers-db:114`, `ddp-scrapers-ca:77`): doing it needs Ramon's own go in the prod session.
* Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
