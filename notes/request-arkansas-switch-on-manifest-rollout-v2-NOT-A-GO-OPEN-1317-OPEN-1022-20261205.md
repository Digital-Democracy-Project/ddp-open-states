# Request v2 (NOT A GO): Arkansas switch-on in two parts. Part A is read-only and answerable now; Part B (the real manifest rollout) holds for Ramon's own go naming Arkansas, after PR #635 is merged (OPEN-1317, PR #635; go-live tracker OPEN-1022; Onboard New States, 2026-12-05)

Nothing in this note is a go. Part B starts only when the PM writes a go note quoting Ramon's own words naming Arkansas, and only after Review Tickets merged PR #635.

**What I need from you:**
1. **Part A, read-only, answer now (no go needed):**
   a. `manage.py onboard_jurisdiction --iso2 ar --check` (read-only). Report every line. Last read 12-04: only `[missing] scorecard rules` (BROKER-695) failed; report any new failing line.
   b. **The #635 dry run in a throwaway copy, not in the live checkout.** `deploy/rollout-manifest.sh --dry-run` reads only `origin/main`, so it cannot test a PR head. Instead, in a new empty folder under /tmp (not the live checkout, nothing in the live checkout touched): `git clone` the repo, `git fetch origin pull/635/head:pr635`, `git checkout -b try origin/main`, `git merge --no-edit pr635` (it merges cleanly today: I did it on the Mac, head `13d0da92`, main `55db76d`). Then report: (i) `diff` of that folder's `jurisdictions.yaml` against the LIVE copy the EC2 checkout serves; (ii) `validate_jurisdictions.py` on it (Mac: 46 valid); (iii) `check-jurisdiction-drift.py --manifest <that file> --ddp-sync-root /opt/ddp-sync` with the host's CURRENT core (7b07f705), do not bring a newer core; (iv) md5 of the three copies (live checkout file, api-v3's copy, inside the api container).
      * **Expected from #635 on top of main:** exactly `ar.status scraping -> live`, `ar.enrollment.replica_routing false -> true`, `ar.enrollment.legbot_replica false -> true` (3 insertions, 3 deletions against main).
      * **Expected extra lines against the LIVE copy that are NOT #635:** the EC2 checkout carries a local edit (your reply fe731db: South Carolina's four lines, same as merged #634, and Arkansas status scraping), and main also holds the New York probing block (#543) that EC2 does not carry. Name every such line; any line not explained by these: stop and report.
   c. **Read-only state of the cluster:** is `sc-0c59bf6110f5` still running (ECS tasks on `ddp-scrapers`), any ddp-sync job in the last 12 minutes, the next scheduled start from `sync_schedule.yaml` timing. The rollout script refuses while any cloud scrape task runs, so I need to know when the cluster is empty.
2. **Part B, the real run, HOLDS for a go note naming Arkansas, after #635 merged.**
   a. Gates (report each, stop on any miss): G1 no ddp-sync job in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC, and not within 20 minutes before any nightly start (the script itself refuses within 10 minutes of 02:00, 02:30, 03:00); G2 manifest md5 equal in the three places before and after; G3 no Arkansas scrape or archive running and 0 ECS tasks (the script's own gate); G4 record "now" (UTC) as the restore point; G5 the host's current core for the drift check.
   b. `git checkout -- jurisdictions.yaml` in the EC2 checkout first (your own stated step: the script refuses tracked local edits; the local edit equals #634 for South Carolina, and Arkansas scraping is already on main), then **pull first, then the script**: fast-forward to main at the merged-#635 commit (PM fills the id at posting), then `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --state ar --dry-run`, report the lines, then the real run only if the dry run's diff equals Part A's (Arkansas's 3 lines plus the named New York and South Carolina lines, nothing else).
   c. Read back `ar`: status live, replica_routing True, legbot_replica True; api-v3 and ddp-sync healthy. No restart (the script restarts nothing; ddp-sync reads the list by modification time).
   d. Read-only smoke checks after: Arkansas answers through the routed path with all 22 bills (session 2027, 22 versions, one each) and 0 votes; `onboard_jurisdiction --iso2 ar --check` again.

**Why:** Ramon 12-05 ~17:30 EST (OPEN-1022): "Yes, switch on with the 22 bills (Recommended)". Votes and scorecard rules follow when the 2027 session opens 2027-01-11. Gates already met: session rows created, people loaded (replica 138, broker 39), outlines ok, 21 stale duplicate documents removed (d97f9be). Your 12-05 21:07 to 21:10 UTC 2025 test (`ar-071f4bd90574`) loaded nothing for 2025 by design and left 2027 at 22 / 22 / 22 / 0 with no duplicates.

**Independent of the rebuild:** the rollout script touches only the checkout, api-v3's manifest copy and reads; it does not use core, the scrapers image or a ddp-sync restart. It does not need to wait for the ddp-sync and api-v3 rebuild (core 5ad51e84), and the rebuild does not need it. It does wait for an empty cluster (SC run) and for the Sunday window.

**LegBot bill count (the PM rule):** LegBot starts only from the archive hook after a scrape that touches documents, or a manual trigger (OPEN-1294). The rollout triggers nothing. At most the 22 Arkansas 2027 bills, one Introduced version each: nothing to compare yet.

**Known gaps (Ramon decided, not blockers):** scorecard rules BROKER-695 and Voatz organization BROKER-233 (both before votes arrive after 2027-01-11); the 2027 end date 2027-05-31 is a PLACEHOLDER (OPEN-1264): the real date is needed before any Arkansas poll.

**Not authorized:** any other state or manifest change beyond the diff named above; a scrape, archive, re-import or recompute; a restart or rebuild of ddp-sync, the broker or api-v3; a LegBot manual trigger; `search_refresh`, `embedding`, any scorecard, session-row or Voatz change; Arkansas polls; Part B without a go note.

**Rollback (Part B):** revert PR #635 (status live -> scraping, both flags false) on main and roll out again, dry run first. Triggers: missing bills or replica read failures on the routed path, unexpected LegBot errors.

**Mac-side check afterwards:** Mac api-v3 and the site show Arkansas as before; no other state's line changed.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>


## Order and timing (added at posting, PM 12-05 night)
* **Do the manifest rollout FIRST (it takes minutes), then the ddp-sync/api-v3 rebuild (go 53594a3) and the PM's scrapers image registration.** The two compete for the same quiet slots: prod's own rule is to rebuild before 01:00Z or after 04:30Z on Sunday.
* The rollout script refuses while any ECS task runs, and within 10 minutes of Sunday 12-06 02:00 UTC. South Carolina's scrape (`sc-0c59bf6110f5`) has run since 21:55Z with a 6 h cap, so the cluster is empty by about 03:55Z at the latest; the realistic start for Part B is after prod's 02:00-04:30Z window, about 05:00Z or later, and only under Ramon's own go naming Arkansas after #635 is merged.
* **The diff must show only the three `ar` lines plus anything you NAME** (EC2's local South Carolina edit, which equals merged #634, and main's New York probing block #543 that EC2 lacks): name them or stop.
* **The end-date placeholder 2027-05-31 (OPEN-1264) needs the real date before any Arkansas poll.** It does not block this rollout.
