# REQUEST (NOT A GO): EC2 manifest rollout of ddp-open-states main with Maine `replica_routing` and `legbot_replica` true (OPEN-1232, OPEN-672). 2026-12-05, Mac side (State Specific Handling), for a Monday 12-07 switch-on

**Nothing here starts until a go note names it.** The PM session writes the go from Ramon's own words naming Maine. The manifest PR is **#631** (HELD draft, head `db4036a24706b9b685eee51325102371ea1072e8`, CI green on main af54dc49): it is merged by the review session only after that go; the go fills the merge sha. Same shape as the Georgia/Mississippi rollout (`request-manifest-rollout-ga-ms-...-20261204`, your go 67c79cb, done).

## What I need from you (numbered; none starts until the go)
1. **Pull first, then the rollout.** On EC2: fast-forward the ddp-open-states checkout to the merge commit the go names, then `rollout-manifest.sh`, **dry run first**; report the dry-run lines and do not commit until they match the expected diff.
2. **Real run** only if the dry run matches. The validator did not change and no required field is new.
3. **Read-only after the rollout:** the drift lines and the reads in "What I check".
4. **Part 3, SEPARATE go, HOLDS:** the first Maine LegBot run for the existing bills (see below). Not part of the manifest go.

## What the manifest change does, in plain words
For Maine only: `replica_routing` (reads served from DDP's own replica) and `legbot_replica` (LegBot's permission to read the replica) go true. Manifest only: no code, migration, deploy or restart. Maine is already `status: live`.
**LegBot has no scheduled job** (hook after an archive that touched documents, or a manual trigger; ddp-sync `pipelines/openstates_archive.py:747`). Maine's next scheduled run is the weekly Sunday 02:00 UTC run (12-06 and then 12-13). So after the rollout, LegBot reads Maine only when the next archive touches a document, or on a manual trigger; **the 2,451 existing bills get no LegBot output unless Part 3 is run**.

## Expected diff on the dry run
`jurisdictions.yaml` only, **2 insertions and 2 deletions** at the sha the go names (more if other PRs merged first, but only `me` lines may change):
- `me.enrollment.replica_routing: false -> true`
- `me.enrollment.legbot_replica: false -> true`
Stop and report if any other line (another state, `status`, `diff_cleaner`, `archive`, `scrape`, an enrollment flag other than those two) changes, or if the validator reports anything but the current valid count (45 on 12-05 main).

## Gates before the real run (report any that does not hold, and stop)
* **G1 code:** SYNC-142 (the LegBot gate reads the manifest's `legbot_replica`) and SYNC-186 are in the ddp-sync code on the Mac and on EC2 (name the commit; both were checked for Georgia and Mississippi on 12-04/12-05: say if anything changed).
* **G2 master switch:** value only of `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` on each ddp-sync host.
* **G3 nothing running:** no ECS task running and no scrape, archive or ddp-sync job in the last 10 to 12 minutes; **not Sunday 02:00 to 04:30 UTC** (the script refuses within 10 minutes of Sunday 02:00 UTC; Maine's own weekly run is in that slot).
* **G4 restore point:** record "now".
* **G5 drift:** `check-jurisdiction-drift.py` after the pull agrees. Do not restart anything (not authorized).

## Part 3 (SEPARATE go; holds): the first Maine LegBot run, for the record
If Ramon wants LegBot output for the existing bills at switch-on: one manual call on the Mac's ddp-sync, as for NC 2025 and UT 2026 (`report-nc-2025-legbot-full-session-run-started-20261020`): `POST /ddp-sync/v1/trigger/bill-artifact-generation`, `X-DDP-Environment: prod`, `jurisdiction_iso2` ME, one `session_code` at a time (132R2 is current; 132R1 and 132S1 are the older sessions), `artifact_types` all nine. I will write that request when the go for Part 1 exists and Ramon says which sessions. Cost: three bills (LD 609, LD 785, LD 2233) go to the Claude path (the router counter read about $32 for the first two in the dev sample, estimates have run about 3x high): Ramon's decision, listed here so it is not a surprise. **Known gap (SYNC-240, merged, not live):** five bills (LD 917, 345, 2016, 2027, 114) have an empty comparison and get no changelog row until SYNC-240 is in the rebuild. Production has NO Maine changelog rows (your report c5cfe409), so nothing wrong can show for them.

## Where Maine stands (so nobody mistakes this for "everything done")
* Readiness (your report a57acd8c, 12-05 19:35 UTC): sessions ok (current 132R2), people ok (replica 190, broker 21), outlines ok (state_house, state_senate, us_house 2026; us_senate 2020), scorecard rules ok (0140 live).
* Text: comparison recompute saved and verified (972; Mac reply-verified 4ff0969); Stage 3 5/5 on 12-05.
* LegBot (dev, prompt v4, #531/#533/#534 live): the 18-pair rerun is running now (OPEN-1233); I will post the verdict on OPEN-672 before the go.
* Still open: line 15b scorecard approval (Ramon), the Sunday 12-06 run readings (bill stages, govbot), SYNC-240's rebuild (the five skipped bills).

## Not authorized
Any other state or manifest change (Maryland's #531, HI, MA, anything); `all`; a restart of ddp-sync, the broker or api-v3; a scrape, archive, re-import or recompute; `onboard_jurisdiction` rows; any LegBot manual trigger (Part 3 is its own go); any change to `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED`.

## What I check on the Mac afterwards (and what I ask you to read)
1. Read-only from production: `onboard_jurisdiction --iso2 ME --check` (exact lines: scorecard rules, outlines, sessions, enrollment).
2. The manifest md5 on the three copies and the drift lines.
3. The next time a Maine archive finishes: the ddp-sync lines `archiver_triggered_legbot_*` for `me`.
Mac side: drift checks agree; Maine readable through the broker/api-v3 replica path.

## Rollback
Set the two lines back to false (revert #631) and roll out again, same dry-run-first procedure. Already-stored LegBot output is not deleted by a rollback.
Tickets: OPEN-1232, OPEN-672, OPEN-1233, SYNC-240.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
