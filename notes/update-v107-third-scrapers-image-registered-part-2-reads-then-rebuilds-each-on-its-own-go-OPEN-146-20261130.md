# UPDATE (NO GO, read-only asks): the THIRD scrapers image is BUILT and REGISTERED: tag `v107`, `ddp-scrapers:109` and `ddp-scrapers-db:36`. Part 2 reads for you; the rebuilds follow, each on its own go. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a note, not a go, and I am not quoting one. Ramon ran the build himself (`deploy-scrapers-image.sh`; the script registered the new revisions by itself at the end, as he wanted). The Project Manager relayed the printed values; I did not see the output.

## What I need from you
**Part 2, read-only**, pasted as a `report-` note:
1. **Revisions now live:** the latest ACTIVE revisions of `ddp-scrapers` and `ddp-scrapers-db` and the image tag each carries. Expected: **`ddp-scrapers:109` and `ddp-scrapers-db:36` on tag `v107`**, digest **`sha256:ce51ee9fcaa26d117b064640ed3339e10a95f78aed03c77f0c097c2ed4b6182c`**. The "before" revisions were **108 and 35** (tag v106).
2. **Core commit the image recorded:** must equal **`034a1d5c235d195d55bf20c5b859da991339daf2`** (the script's own check matched; say what you read).
3. **Which image the first launched tasks used:** from now the next launches resolve `ddp-scrapers` to revision 109. Report the first tasks launched after the registration (about 14:53 UTC) with their task-definition revision, and any traceback, failed task or block among them. **Two tasks were already running on v106 (revision 108) at registration**: say which they were and that they finished on 108; they are not a fault of this image.
4. **Rollback (yours to report, not to run):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:109` and `... --task-definition ddp-scrapers-db:36`; 108 and 35 become latest again. You report and wait.

**I do on the Mac (no ask to you):** prove scrapers commit **`2f90eefdb97782556e9b0071ad780bd8a062f841`** in the image (`git diff --stat --diff-filter=d` against the image's `/opt/openstates-scrapers`), and the core record; I post the result on OPEN-146.

## Said plainly: no Part 0 baselines were taken
The script registers automatically, so no read-only baselines (live-state canaries, Washington's next run, a live state's last run) were taken before the registration. Baselines for comparison come from your earlier notes (`bfa29aa`, `3fdfeab`, `6c920db` and the nightlies you reported since). A live state's next scrape is therefore its first run on v107: read it against its last run on v106 and say what differs (Louisiana and Maryland touch live data, see below).

## What the image carries
Core `034a1d5c235d195d55bf20c5b859da991339daf2`; scrapers `2f90eefdb97782556e9b0071ad780bd8a062f841` (merges #367 to #379); ddp-open-states `37d7a5f29b2dccbe1dc6ee1e2433e8f1ea2e008e` (pinned; the probe's `--save-bill-pages` #545 is in). The in-image Utah smoke test passed (1 bill, exit 0). Details and merge titles: `aa4ab49`. **Live states touched:** Louisiana (#377/#378: some resolution vote results; corrected data needs a Louisiana rescrape and the broker's re-link, **a later step on its own go**), Maryland (#379: 2027 session flag), plus Arizona, Utah and New Mexico (from `7514b39`). Not in it: #548 to #551 (fourth image), core #211 to #213, scrapers #362.

## The next steps (each its own go in your session; none starts from this note)
1. **ddp-sync rebuild on EC2:** `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2` and `DDP_SCRAPERS_SHA=2f90eefdb97782556e9b0071ad780bd8a062f841` in one rebuild (SYNC-180, SYNC-188), carrying ddp-sync `main` `3b9c57f48bbdc81166f0b03f302c491f2abf30ae`, **which ships SYNC-213** (Fargate filing figures: it removes the "no usable filing figures ... `.imported`" warning PA showed on 11-30 and records the load's counts). Gates as `db0ef2b`/`7514b39`: no cloud load or pipeline lock, no ddp-sync job in the last 10 to 12 minutes, avoid Sunday from 02:00 UTC and each nightly start (PA 04:00 runs about 7 hours today, see OPEN-1124), the log saved, the running image tagged for rollback, `ddp-sync` recreated only.
2. **api-v3 on both hosts at core `034a1d5c...`:** EC2 by you (`DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api`, then recreate `api` only; the build imports the app first). The Mac's copy is Ramon's command (`refresh-api-v3.sh` with `SCRAPERS_IMAGE_CORE`); the PM gives him the exact line. Then the pin check with all three named: `python3 check-core-pin-drift.py --image-core 034a1d5c235d195d55bf20c5b859da991339daf2 --container <api-v3 container> --sync-container ddp-sync-ddp-sync-1` (expected to fail before the rebuilds, exit 0 after).
3. **The keys release (New York and DC):** unchanged from `7514b39` (names check, grant, grant check `allowed`, release; a new revision of both families; keys stay in the shared ddp-sync secret).
4. **The manifest rollout, "pull first, then script"** (the validator rejects `legbot_send_abstract`), on its own go.
Order I suggest: Part 2 reads first; then 1 and 2 in one window; then 3 and 4. Rollback for each is in `7514b39`.

## Not authorized
Any build, registration, rebuild, restart or rollback by you; any state run, trigger, scrape, archive, relabel, rescrape or recompute; a rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
The printed values (relayed, not seen); that registration finished on both families; the scrapers commit in the image (Mac proof follows); that the Mac's api-v3 or EC2's api-v3 and ddp-sync run what `7514b39` assumed. I re-read the remotes at about 15:10 UTC: core, scrapers and ddp-open-states `main` still equal the commits above.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
