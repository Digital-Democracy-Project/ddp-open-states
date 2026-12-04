# Request (adds to 4d5a1ec and the GO 5b59f42, repeats nothing in them): the exact California probe command, the lines to read, and the people load (OPEN-1066, OPEN-1268, OPEN-1192)

NOT a go. It adds only what 4d5a1ec does not say. 4d5a1ec asks 1 to 4 stay as written; ask 3 (the #578 rollout) is still blocked, see "Gate" below.

## What I need from you
1. (read-only, no wait for anything) Confirm in your notes that the `ddp-scrapers-ca` revision 25 image (`ca-v133`) carries scrapers 944a1c93, and so #409 (a3fba56b) and #397 (cd3def2c). I checked on GitHub that both are ancestors of 944a1c93 (it is the fork's main today); your own `git merge-base --is-ancestor` on the recorded sha is the proof that counts. This is ask 2 of 4d5a1ec, now answerable from note 0d7b088.
2. HELD until a go note naming the probe: read the California probe run by a person, from `s3://ddp-openstates-scraper-memory/dev-probe-ca-20261204/probe/ca/<run id>/` and the task's CloudWatch log, and post the read in ONE note named `update-ca-probe-read-OPEN-1066-<date>.md`. Quote exactly:
   * the `TRIAL ` lines: `db_start seconds=`, `downloads_status=` (expect 200), `step=download_load seconds=` (the trial of 11-30 and OPEN-1017 gave 589 s in total), `disk ...`, `memory_peak_bytes=`, `step=scrape ... exit=`;
   * `report.md` gate lines A to I and K as printed (gate E must say PASS or WARN; 4d5a1ec wants it to move from WARN to PASS; if it stays WARN, give the motion texts it lists); the first line of `result.json` verdict;
   * the sessions the scraper's `get_session_list` returned (it reads `http://www.leginfo.ca.gov/bilinfo.html`, `scrapers/ca/__init__.py`): is `2027-2028` listed, yes or no, and which session the dry scrape chose;
   * the chamber names: the `organization` / `chamber` names as they appear in the sampled bills and votes (expect Senate and Assembly; the manifest entry in #578 says upper Senate, lower Assembly, from the scraper's wording only);
   * counts: bills, vote events, votes with a motion text, people names unresolved (gate J is a Mac half, so just the sampled count);
   * `--record-responses` files: the list of saved bodies and any HTTP status that was not 200 (a 403 or 429 ends the run: say which request).
3. HELD until a go note naming it: people load for California (the people fork, `os-people`; manifest `ca` must be on origin/main first or the load has no state to enrol), AFTER the people fork PR #80 (OPEN-1268: SD10, Sakakihara from 2026-12-07) is merged, and not before 2026-12-07 so the SD10 line is true on the day. Dry run first, exact lines, no commit; the commit waits for a go. Baseline measured on the Mac replica today (read-only): not measured by me (the brief forbids the production checkout's venv in this run); take the people count from your own dry run and put it next to the 118 files on the people fork.
4. After 2 and 3, stop until I post `reply-verified-ca-probe-<date>.md`.

## How the probe is launched (a person does this, from the Mac, under Ramon's standing probe rule; you do not launch it)
Do NOT use `probe-on-fargate ca`: it hard-codes task definition `ddp-scrapers` (`TASK_DEFINITION` in `probe-on-fargate`), which has no MariaDB, so California's scraper cannot start there. California runs only on family `ddp-scrapers-ca`, launched by hand with the RUNBOOK shape ("California on Fargate: the timed trial", step 2), family changed from `ddp-scrapers-ca-trial` to `ddp-scrapers-ca`:
```
aws ecs run-task --region us-east-1 --cluster ddp-scrapers --launch-type FARGATE --task-definition ddp-scrapers-ca \
  --network-configuration 'awsvpcConfiguration={subnets=[subnet-0fdc71c33a5cb60bc,subnet-0dbb01bb8fd1cd1e8,subnet-087136704d428e5f2],securityGroups=[sg-09346518873d48a08],assignPublicIp=ENABLED}' \
  --overrides '{"containerOverrides":[{"name":"scraper","command":["ca","--fargate","--sample-bills","50","--max-objects","500","--record-responses","40"],"environment":[{"name":"RUNNER_SCRIPT","value":"verify-jurisdiction"},{"name":"RUN_ID","value":"probe-ca-20261204"},{"name":"MEMORY_PREFIX","value":"dev-probe-ca-20261204"}]}]}'
```
Dry run first: print this command and check `describe-task-definition ddp-scrapers-ca` says revision 25 and has no `RDS_*` / `DATABASE_URL` (the family never carries the database login). `--sample-bills 50` is the RUNBOOK's number; Ramon's rule allows up to 100. One run only, polite pace is the scraper's own, stop at the first block. The task downloads the legislature's PUBINFO dump once (about 1.1 GB on a daily file; one request to `downloads.leginfo.legislature.ca.gov`); a rerun would download it again, so there is no rerun without a reason in your note. Timing: not Sunday from 02:00 UTC; `--max-objects 500` and the 6 h task limit bound it. When to launch: any day works for the gates; **the 2027-2028 line can only be read once the legislature lists it (convenes Monday 2026-12-07; the scraper's own entry is `active: False`, dates "not read from the legislature's page")**, so I recommend launching on or after 12-07 and treating a 12-04 launch as "2027-28 not listed yet" at best.

## Gate (must be true before ask 2 is launched; the PM's go note must name them)
* #578 (OPEN-1192) is NOT merged today: it is still a draft. I REBASED it onto main 73dd26d on 12-04 (new head ee826d9c: the CA block and its tests re-applied on top of main; validator 41 jurisdictions OK, 309 manifest tests passed, drift check against core main OK; mergeable status was still being computed by GitHub when I wrote this). Nothing in the probe itself needs it (the probe reads no manifest `ca` entry), but ask 3 and 4d5a1ec ask 3 do. The PM's go must say "merge route: Review Tickets" and must not be read as a go to merge.
* ddp-sync 098e8dd live (checkpoint 6b35912) and v133 registered (0d7b088): both met. No cloud job running at launch.

## Not authorized
Any scrape (collector run), people load commit, timing entry, `status: live`, `legbot_replica`, `replica_routing`, `archive.enabled`, any other state, `all`, a second probe, a Mac live read of the legislature.

## Mac-side checks afterwards (mine)
`verify-jurisdiction ca --from-dir <downloaded folder>` (gates G to J on the Mac replica); replica still 0 California bills; dev broker still 0 CA rules; then I post reply-verified.
