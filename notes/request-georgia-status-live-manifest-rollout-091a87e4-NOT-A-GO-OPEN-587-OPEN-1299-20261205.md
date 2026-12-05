# Request (NOT A GO): EC2 manifest rollout of ddp-open-states main `091a87e4110adaf56ffad46f2774cf0aef9ac651` so Georgia reads `status: live` (OPEN-587, OPEN-1299; Onboard New States, 2026-12-05)

Nothing starts until the PM writes a go note naming Georgia from Ramon's own words ("Yes, merge it: Georgia goes live", 12-05 pop-up; his go to you in the prod session is still needed).

**What I need from you:**
1. **Pull first, then the rollout script, dry run first.** Fast-forward the EC2 ddp-open-states checkout to `091a87e4110adaf56ffad46f2774cf0aef9ac651` (main after #624), then `deploy/rollout-manifest.sh` DRY RUN. Report: commits pulled; that `jurisdictions.yaml` differs from the live copy at `760ce71c` in exactly one line, `ga.status: scraping -> live` (I checked: `git diff 760ce71c 091a87e4` is 1 file, 1 insertion, 1 deletion); validator count; drift lines; md5 of the three copies. Expected md5 of `jurisdictions.yaml` at `091a87e4`: `c94c526fca2d40bc25a6f20fc9710cb9`.
2. **Real run only on the go note.** Then read back `ga` (status live, replica_routing True, legbot_replica True) and that api-v3 stays healthy.

**Why:** Georgia's quality and scrapability gates pass (OPEN-587 comments 27666 and 27677; Ramon accepted the 11-28 sample for line 13). Routing and LegBot are already live on EC2 (your checkpoint 440f9fe, manifest 760ce71c, 12-05 05:42 UTC). This is the last line. LegBot's bill count does not change with this line (the status is not a LegBot trigger; LegBot starts only from the archive hook after a scrape that touches documents, or a manual trigger).

**Drift warning (from the dev):** `check-jurisdiction-drift.py` ERRORS against openstates-core main `5d096ba3` for Mississippi (its `clean_text` now chains three cleaners). It is fine on the host's core `7b07f705` (the core ddp-sync and api-v3 run per checkpoint 27d53f9). Run the drift check with the host's core, and **do not carry a newer core** into this rollout; a rollout with a newer core is blocked until `check-jurisdiction-drift.py` is updated (assigned to Votebot Upgrades).

**Gates before the real run (report any that does not hold and stop):** G1 no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes before Georgia's Friday 12:00 UTC row, Sunday 02:00 UTC or any nightly start; G2 the manifest md5 equal in the three places before and after; G3 no Georgia scrape or archive running; G4 record "now" (UTC) as the restore point.

**Not authorized:** any other state or manifest change; a scrape, archive, re-import or recompute; a restart or rebuild of ddp-sync, the broker or api-v3; a LegBot manual trigger; `search_refresh`, `embedding`, any scorecard or Voatz change.

**Rollback:** set `ga.status` back to `scraping` in the manifest (revert of #624) and roll out again, dry run first.

**Mac-side check afterwards:** Georgia reads through the Mac api-v3 and the site as before; no other state's line changed.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
