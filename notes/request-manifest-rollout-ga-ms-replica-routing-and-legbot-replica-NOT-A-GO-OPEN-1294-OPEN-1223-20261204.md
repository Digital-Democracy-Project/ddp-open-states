# REQUEST (NOT A GO): EC2 manifest rollout of ddp-open-states main with Georgia and Mississippi `replica_routing` and `legbot_replica` true (OPEN-1294, OPEN-1223, OPEN-973). 2026-12-04, Mac side (Onboard New States)

**Nothing here starts until a go note names it.** Ramon's decision (PM-session pop-up, 2026-12-04): "ok, let's switch georgia on now, and do the same for mississippi (which was the same situation)". The PM writes the go from his words. This request is the checklist for that go.

**What I need from you** (numbered; none starts until the go):
1. **Pull first, then the rollout.** On EC2: fast-forward the ddp-open-states checkout to the merge commit the go names (the go fills the sha: main after #621 and #600 are merged), then `rollout-manifest.sh`, **dry run first**. Report the dry-run lines and do not commit until they match the expected diff below.
2. **Real run** only if the dry run matches. The validator did not change and no required field is new, so the host's current validator accepts the manifest (OPEN-532 does not bite).
3. **Read-only, after the rollout (no go needed beyond this one):** the drift lines (below) and the three reads in "What I check".

## What this does, in plain words
For Georgia and Mississippi only, it turns on (a) reads served from DDP's own replica and (b) LegBot's permission to read the replica. It changes the manifest only: no code, migration, deploy or restart.
- PRs: **#621** (GA: `replica_routing` and `legbot_replica` true), **#600** (MS: the same two lines). **#531** keeps only Maine and Maryland, which are NOT part of this request.
- LegBot has no scheduled job. It starts only from the hook after an archive that touched documents, or a manual trigger (ddp-sync `pipelines/openstates_archive.py:747`; OPEN-1294 comment 27422). Worst case for Georgia is its 176 special-session bills (2026_ss); no old-bill sweep. Ramon accepts this.

## Expected diff on the dry run
`jurisdictions.yaml` only, **4 insertions and 4 deletions** (at the sha the go names; the commit count depends on what else merged first):
- `ga.enrollment.replica_routing: false -> true`
- `ga.enrollment.legbot_replica: false -> true`
- `ms.enrollment.replica_routing: false -> true`
- `ms.enrollment.legbot_replica: false -> true`

Stop and report if any other line (another state, `status`, `diff_cleaner`, `legbot_send_abstract`, `archive`, `scrape`) changes, or if the validator reports anything but 40 jurisdictions valid.

## Gates before the real run (report any that does not hold, and stop)
* **G1 code:** SYNC-142 (the LegBot gate reads the manifest's `legbot_replica`) and SYNC-186 (no hand-off after an archive for a state with `legbot_replica` false) are in the ddp-sync code running on the Mac and on EC2. Name the ddp-sync commit each runs. (Both tickets read In Review on 12-04; `_legbot_allowed_codes` is `session_pipeline_runner.py:100`, the refusal is `scraper_triggered_legbot.py:222`.) If either is missing, stop: LegBot would then run for a state that is off, or ignore the line.
* **G2 master switch:** read-only, report the value of `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` on each ddp-sync host (value only, not the file). It is the switch that decides whether the hook runs at all.
* **G3 nothing running:** no scrape or archive running (`ps`, ECS), not Sunday 02:00-04:30 UTC, no ddp-sync job in the last 10 to 12 minutes. Georgia's weekly row is Friday 12:00 UTC, Mississippi's is the default Sunday 02:00 UTC: avoid starting the rollout in the hour before either.
* **G4 restore point:** record "now" (you cannot read the RDS latest restorable time).
* **G5 drift:** `check-jurisdiction-drift.py` after the pull agrees (40 jurisdictions). If it says ddp-sync's or the broker's own lists changed, report the exact line; **do not restart anything** (not authorized).

## Not authorized
Any other state or manifest change (Maine and Maryland in #531, HI, MA, anything); `all`; a restart of ddp-sync, the broker or api-v3; a scrape, archive, re-import or recompute; `onboard_jurisdiction` session rows; a LegBot manual trigger; any change to `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED`.

## What is still open per state (so nobody mistakes this for "fully ready")
**Georgia**
* OPEN-964: SB 503 (enacted) has a 2,113-character "SB 503/AP*" as its latest version after a 78,587-character substitute; LegBot would call the whole Act "gone". The fix is In Review. Your 12-02 read could not read the signed Act (only the site's page shell), so the signed-text check is still open. This is a text risk if SB 503 is among the bills a Georgia run touches.
* Readiness check (`onboard_jurisdiction --iso2 ga --check`) as read from production: not read by the Mac side. Please include it as read 1 below.
* Session rows (broker): a separate go after this rollout.

**Mississippi**
* LegBot gate (OPEN-669 line 17) is met per comment 27075: sample run 30 of 30, text checks, session rows (your d76bdea5, 12-01), people. OPEN-1262 and OPEN-1263 (cleaner nits) are not built and were recommended not to gate.
* Line 14 (outlines): not verified; needs your read-only broker `--check` (BROKER-465).
* Line 15b (scorecard vote-PDF tally compare): open; waits on your read of probe prefix `dev-probe-ms-20261202-v117` (request 16e444c, still owed on 12-03). It gates scorecards, not routing or LegBot.

## What I check on the Mac afterwards (and what I ask you to read)
1. Read-only, from production: `python manage.py onboard_jurisdiction --iso2 ga --check` and `--iso2 ms --check`: post the exact lines (scorecard rules, outlines, session rows, enrollment line).
2. Read-only: for MS, the 20-bill tally read of the v117 probe, if not already posted.
3. Read-only, the next time a Georgia or Mississippi archive finishes: the ddp-sync log lines `archiver_triggered_legbot_*` for that state (skipped, no sessions touched, or a session code), so we see which session LegBot was handed.
Mac side: drift checks agree; GA and MS readable through the broker/api-v3 replica path; no LegBot run for any session other than the ones the lines above name.

## Rollback
Part 1: set the four lines back to false in the manifest (a revert of #621 and #600) and roll out again, same dry-run-first procedure. `replica_routing` false returns reads to the previous path; `legbot_replica` false stops the hook and the manual trigger for that state. Already-stored LegBot output stays (it is not deleted by a rollback; deleting it would be a separate request). No code or schema changed, so nothing else needs undoing.

Tickets: OPEN-1294, OPEN-1223, OPEN-973 (OPEN-669 for Mississippi, OPEN-990-style go-live checklists untouched).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
