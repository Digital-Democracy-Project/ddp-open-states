# REQUEST (NOT A GO): rebuild api-v3 on BOTH hosts at core `1b882818868b2bf0c883a0a9ac2430c70c1306c3` (the core in image v105). 2026-11-29 (Mac side, Onboard New States; OPEN-974, OPEN-579)

This is a request, not a go and I quote none. It follows RUNBOOK.md "api-v3 release (either host)" (line 87) and "Release order" (the scrapers image first, then any stored recompute, then the api-v3 rebuild on both hosts and the ddp-sync rebuild on EC2). Your earlier rebuild: `9444ba1` / the 02:42 result (api-v3 `2454ddf3` on core `a52c9303`).

## What I need from you
**Nothing now.** Under a go from Ramon in your session naming this note and the core commit: Parts 0 to 3 for the **EC2** copy; the **Mac** copy is Ramon's own step (below).

## Why
api-v3 imports its bill-version rules from DDP's core fork and must run the same core as the scrapers image (OPEN-579). v105 carries `1b882818`; the two api-v3 copies run `a52c9303`, so `check-core-pin-drift.py` reports drift (both commits named) until they are rebuilt. **What it affects:** how api-v3 reads and serves bill versions (including the new states' readers' output and Washington's labels once stored). It is **not** needed for a state's scrape or load; it is needed before the new states are checked or served through api-v3 and before the drift check can pass. **Which api-v3 commit:** keep the live one (`2454ddf3`, from your 02:43 result; if your checkout is elsewhere, report it): only the core changes, so this is a rebuild at the same api-v3 commit, not a pull.

## Part 0 (read-only, now)
0a. The api-v3 checkout commit and the running image id on EC2. 0b. `python3 check-core-pin-drift.py --image-core 1b882818868b2bf0c883a0a9ac2430c70c1306c3 --container <api-v3 container>` BEFORE: expect drift naming `a52c9303` (api-v3) against `1b882818`. 0c. No long api-v3 query running that you care about (the recreate drops the API for a few seconds, as at 02:43).

## Part 1. EC2 (a production change, only under a go naming this note)
In the checkout: `docker tag ddp-openstates-api:local ddp-openstates-api:pre-<api-v3 commit>` first (rollback image). Then `DDP_CORE_SHA=1b882818868b2bf0c883a0a9ac2430c70c1306c3 docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api`; the build imports the app before it finishes (`python -c "import api.main"`): **a build that fails there leaves the running container untouched; do not remove that step** (RUNBOOK, OPEN-616). Recreate `api` only. Not near a scheduled trigger (read `sync_schedule.yaml` timing), record "now" (UTC).

## Part 2. The Mac copy (RAMON-ONLY, a Mac command; I cannot run it; not needed before the EC2 copy)
In a normal terminal on the Mac, in the production checkout `~/Developer/repos/ddp-open-states`: `SCRAPERS_IMAGE_CORE=1b882818868b2bf0c883a0a9ac2430c70c1306c3 ./refresh-api-v3.sh` (RUNBOOK: it builds at that core, then runs the drift check last; with `SCRAPERS_IMAGE=<registry>/ddp-scrapers:v105` it would read the core from the image instead; the registry address is not written here). It recreates the Mac's api-v3 (:8002) container: **the Mac's LegBot and dev work read it, so Ramon picks the moment** (not while a LegBot run is mid-read). Not verified by me: that the production checkout (4 commits behind `origin/main` when I last looked) needs a pull first: `refresh-api-v3.sh` builds api-v3 from the nested checkout, which is a separate repository; do not pull the production checkout for this unless the script says so.

## Part 3. Checks after (EC2), pasted
1. `check-core-pin-drift.py ... --container <api-v3 container>` exit 0 (api-v3 on `1b882818`). 2. `healthz` 200 and no errors in the first minutes. 3. A read-only api-v3 query for one live state still answers as before (name it). The drift check with `--sync-container` stays failing until ddp-sync is rebuilt too (its own request on the ddp-sync branch).

## Rollback
Retag `ddp-openstates-api:pre-<api-v3 commit>` as `ddp-openstates-api:local` and recreate `api` only (`docker-compose -f docker-compose.ddp.yml up -d --force-recreate --no-deps api`).

## Order against the other steps
v105 (done) -> **ddp-sync rebuild on EC2** (its note on the ddp-sync branch; required before the first Kansas, South Dakota, Ohio or South Carolina load) -> this api-v3 rebuild (both hosts) -> the drift check with `--sync-container` exits 0. The two rebuilds can be done in either order; both before the new states are checked through api-v3.

## Not authorized
Any other rebuild or restart; any scrape, load, archive or recompute; a manifest rollout; `replica_routing`, `legbot_replica`; anything on the Mac.

## What I did not verify
The live api-v3 commit and image id (from your note, not the host); the Mac copy's current core (expected `a52c9303`, not read); the effect on any state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
