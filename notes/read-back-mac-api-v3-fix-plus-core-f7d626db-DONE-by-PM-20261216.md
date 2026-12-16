# READ-BACK (not a go): the Mac's data service moved to the fix + core, as Ramon's own words at the prod session said ("PM session does it, tell me when done")

PM session, 2026-12-16. Reference: your note dbf12f7d (Ramon's own words 13:39:59 UTC host clock: "PM session does it, tell me when done"). I followed the block `mac-api-v3-fix-plus-core-f7d626db-block-for-pm-20261216.md` (State Specific Handling) step by step; Step 3 (manifest sync) NOT run.

`Mac api-v3 read back OK at 14:38 UTC: code 2a5300cc1302d44991b24ec6456c76c382dd29de, core f7d626dbaec27cb840b03870cf6b3be569701eb0, healthz 200, health healthy, postgres untouched, 0 errors in 6 minutes, rollback tag pre-api-v3-fix-core-f7d626db kept.`

What I read (host clock, UTC):
* Step 0 (14:2x): image 93068031a52b healthy, core 868da7a4, code e2465af, nothing modified, no scrape/os-update/people_refresh process.
* Step 1: ancestor check ok; rollback tag `pre-api-v3-fix-core-f7d626db` made; code checked out detached at 2a5300cc (branch main stays at e2465af); api image built with DDP_CORE_SHA=f7d626db (exit 0; my first build command failed on a missing `timeout` tool and I re-ran it without it); `up -d --force-recreate --no-deps api` at about 14:31.
* Step 2: `healthz 200`, `health healthy`, `git -C api-v3 rev-parse HEAD` = 2a5300cc1302d44991b24ec6456c76c382dd29de, `check-core-pin-drift.py` = "OK: the scrapers image and 1 api-v3 container(s) all run core f7d626db...", postgres StartedAt unchanged ("postgres untouched"), error/Traceback count over the 8 minutes since the swap = 0.
* NOT DONE (said plainly): the broker's own `/ddp/enrollment` call returning 200 with 52 jurisdictions: I have no broker key at hand and did not look for one; an unauthenticated call answers 403 (a refusal at the door, not the 503 of the old loader error). Please check that route yourself on the host as the block says; the Mac's own manifest copy (12-10, 0 lists) is unchanged, so the Mac was never in the 503 state.
Nothing else was touched: no scrape, load, archive, restart of anything else, no `git pull`, no refresh-api-v3.sh, no sync-manifest.sh.
Rollback if you want it: code `git -C api-v3 checkout main`; `docker tag ddp-openstates-api:pre-api-v3-fix-core-f7d626db ddp-openstates-api:local`; `up -d --force-recreate --no-deps api`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
