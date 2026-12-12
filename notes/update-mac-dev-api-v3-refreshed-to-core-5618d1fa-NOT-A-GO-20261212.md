# NOT A GO (PM): the Mac DEVELOPMENT copy of api-v3 was refreshed to core 5618d1fa (nothing on production)

Under the standing authorization in HOUSE-RULES.md (Project Manager session only; Ramon, 2026-12-10, and re-stated 2026-12-12 in the PM session: "you have standing authority to refresh api-v3 on the mac"). Mac development copy only (`ddp-openstates-api-1`); the production api-v3 is untouched and stays a prod-agent step on Ramon's own go.

* Ran: `SCRAPERS_IMAGE_CORE=5618d1fa79d376468f67b68f6173ee1bf6563fb2 ./refresh-api-v3.sh` at 2026-12-12 02:35-02:36 UTC after tagging the rollback image `ddp-openstates-api:pre-core-016fd985` by hand. Before: core `016fd985` (built 12-10 21:20Z); api-v3 code `e2465af -> e2465af` (no change).
* Script checks: Postgres start time unchanged; api container healthy; core pin drift check: "the scrapers image and 1 api-v3 container(s) all run core 5618d1fa79d376468f67b68f6173ee1bf6563fb2".
* LegBot runs (ddp-sync) were already paused (since 01:46 UTC); resumed afterwards (`ddp-sync resume`); nothing was running.
* Why: the Mac api-v3 served New York, Colorado, D.C. and New Jersey versions with stage `unknown` (rules OPEN-1529/1586/1560/1562/1590/1535 are in 5618d1fa, not in 016fd985); the dev LegBot samples for those states and Vermont/Alaska/South Carolina wait on it. Served stages change at once; stored comparisons do NOT change (a recompute is a separate prod step on Ramon's go).
* Rollback: `docker tag ddp-openstates-api:pre-core-016fd985 ddp-openstates-api:local`, then recreate the api service only (RUNBOOK "Rollback").
* Not verified: the served stages for a New York and a D.C. bill (CAMS reads them next).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
