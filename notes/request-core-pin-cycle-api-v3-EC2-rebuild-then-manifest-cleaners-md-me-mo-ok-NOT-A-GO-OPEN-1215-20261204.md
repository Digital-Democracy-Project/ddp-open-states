# REQUEST (NOT A GO): move api-v3 on EC2 onto the new scrapers image's core, then roll out the manifest with real text rules for Maryland, Maine, Missouri and Oklahoma (OPEN-1215, OPEN-1208). 2026-12-04, Mac side (State Specific Handling)

**What I need from you** (numbered; none starts until a go note names it):
1. **After image v133 is live:** read-only: post the `core <sha>` that `deploy-scrapers-image.sh` printed for v133 (the PM hands it over; expected `ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf`, core main at 12-04 07:49 EST, includes the four cleaners below; use the printed one if it differs) and which `ddp-scrapers` revision is live.
2. **api-v3 on EC2, rebuild at that core (part A).** `DDP_CORE_SHA=<the full sha> docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api`, recreate `api` only, then `python3 check-core-pin-drift.py --image-core <the full sha> [--container <api-v3 container>]` from the checkout (RUNBOOK, "api-v3 and the scrapers image must run one openstates-core commit"). Tag the running image first as `ddp-openstates-api:pre-<api-v3 commit>`. The Mac's api-v3 (:8002) is rebuilt on the Mac side by `refresh-api-v3.sh`, not by you.
3. **Manifest rollout (part B, after A is checked).** Merge of draft PR #619 (set `quality.diff_cleaner` to `clean_md_text`, `clean_me_text`, `clean_mo_text`, `clean_ok_text`: four lines) and then the usual `pull first, then rollout-manifest.sh` (the validator did not change; no new required field). This changes the manifest only.

## Why
Ramon, 2026-12-04, /ask-me on the red validate check: "Update the core version our servers run, then switch those four states to their real rules" (md, me, mo, ok). Core main already carries `_clean_md_text`, `_clean_me_text`, `_clean_mo_text`, `_clean_ok_text`, but the manifest says `none` for these four because the live core pin has no such cleaners and the drift check fails otherwise (so every held state PR fails CI). After A and B the stored comparisons for these four states use their real cleaners on api-v3 and in the scrapers image.

## Gates before each write (all must hold; report any that does not and stop)
* **G1** image v133 (or any image whose core is the one named) is live and `ddp-scrapers` shows it; the code you build is the sha I name, full 40 hex (the build refuses anything else).
* **G2** no scrape or archive running (`ps`/ECS), not Sunday 02:00-04:30 UTC (12-06 is a Sunday), no ddp-sync job in the last 10 to 12 minutes.
* **G3 (part B only):** part A's check printed agree (exit 0) for EC2's api-v3, and the Mac side reports its api-v3 agrees.
* **G4:** record "now" as the restore point (you cannot read the RDS latest restorable time).

## What I check on the Mac afterwards
`check-core-pin-drift.py` on the Mac (api-v3 :8002 vs the image); `check-jurisdiction-drift.py` against core main (passes now locally); CI on the held state PRs (#603, #599, #600, #607, #614, #615) turns green once #619 is in main; one Maryland, Maine, Missouri and Oklahoma bill comparison read from the replica (no rewrite).

## Rollback
Part A: retag `ddp-openstates-api:pre-<commit>` as `:local` and `up -d --force-recreate --no-deps api`. Part B: the previous manifest (`git revert` of #619 on main, then the rollout script); the manifest change does not touch stored data.

## Not authorized
Any other state, `all`, a scrape or archive, a recompute or relabel (`recompute-diff-order` or anything that rewrites stored comparisons for these four states: a separate request if wanted), a restart of anything but `api`, any other core commit, ddp-sync (see the ddp-sync note), the people copy, `.env`.

## Related
ddp-sync's own rebuild at the same core is the ddp-sync note of today (`request-core-pin-cycle-ddp-sync-rebuild-...`). Image v133 request: `request-scrapers-image-v133-...20261204`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
