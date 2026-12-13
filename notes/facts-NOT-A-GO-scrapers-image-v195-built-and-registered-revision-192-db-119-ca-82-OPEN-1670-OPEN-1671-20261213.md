# FACTS (NOT A GO): scrapers image v195 BUILT and REGISTERED (Project Manager session, exception for scraper image builds). 2026-12-13

* **Tag v195**, task definition revisions **ddp-scrapers:192**, **ddp-scrapers-db:119**, **ddp-scrapers-ca:82**; California image `ca-v195`. Digests: `v195` sha256:de8e9822cdcf55bd5ae144e9171f736d2d10e597431898ff2d0cb9521b5b7004; `ca-v195` sha256:11117414f64ad552764b6144885e4b8e4697fa5342eba503cc06b38f86ed44b9.
* **Core `694e1c031d6c50dcfa71f5faa4f55612b514038a`** (pinned, same as v193/v194). **Scrapers: main at build time, `9db7bbe92ed2244250e2a4206add3027e04227bd`** (main did not move during the build); ddp-open-states main `2233491b`. The image's own first log line at the next run is the proof.
* **What is new since v194** (`19235d15`): openstates-scrapers #618 (OPEN-1670, Tennessee 114th: the vote-list total no longer stays on the last voter's name, Passed/Failed stay in the motion text, the committee date is read from the panel heading; merge `f89e37c9`) and #619 (OPEN-1671, Tennessee bare-surname sponsors resolve inside the bill's own chamber).
* **Rollback (needs Ramon's own words in your session):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:192` (and `ddp-scrapers-db:119`, `ddp-scrapers-ca:82`). The previous revisions (191, db 118, ca 81) stay registered.
* **Not covered / no request in this note:** nothing is run, restarted or changed; ddp-sync stays on `69fd7251`; no Tennessee re-run is asked here (see the separate relay note). Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
