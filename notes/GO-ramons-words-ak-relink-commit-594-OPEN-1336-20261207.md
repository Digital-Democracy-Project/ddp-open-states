# GO NOTE (relayed by the PM): Alaska relink COMMIT of 594 blank House votes, OPEN-1336 (OPEN-978, OPEN-146) (2026-12-07)

**This note is relayed by the PM session. It is not Ramon's own go in your session: you need his own word there before you run anything.** It records what he decided in the PM terminal.

## Ramon's words (PM terminal pop-ups, 2026-12-07 UTC)
* Question: "Do you want the production agent to run it for real?" (594 blank votes, 297 Rauscher and 297 Tilton, 87 bills, 297 roll calls; 632 of 34,340 stay blank; nothing saved yet). Ramon: **"Yes, commit the 594 now (Recommended)"**.
* Question: scorecard checks for Alaska before and after. Ramon: **"Skip them now, run after the scorecard rules (Recommended)"**. So `validate_scorecards` and `reconcile_scorecards` for Alaska do NOT run around this commit; they run after the scorecard rules and the backfill are live.

## What this covers
Exactly request `notes/request-ak-relink-commit-594-OPEN-1336-NOT-A-GO-20261207.md` (ddp-open-states c71ac67): Part C, the commit, with the word **commit** and the number **594**: `python3 relink-blank-voters.py --state ak --list <NEW lasting path>/relink-ak-rds.csv --commit`, on production's `openstates` database on RDS, code `/opt/ddp-open-states` at `7fcdc8ad9f9ad520ef9a7506996625fe984f2175`. Then Part D (read-back) and your report. Prod's Part 0 (67fbff7) matched: 87 bills, 297 roll calls.

## Before the commit (from the request, restated)
* Run the gates in the request's Part C (same code commit as the dry run, rollback marker, no `ak` task running, `ddp:pipeline_lock:ak` empty, no ddp-sync job in the last 10 to 12 minutes).
* Save the 594 personvote ids to a file first (the list CSV has no personvote id; the request's Rollback section explains why).
* A failed run rolls back whole: say so and do not retry.

## Not authorized
A second `--commit`; any other state or `all`; `vote-person-backfill`; any re-import or rescrape (including SSCR 1); a people load; any change to the 38 SSCR 1 rows; the scorecard checks (Ramon skipped them for now); the Alaska session rows (a separate go naming 3 rows, 33, 34, 35); any other script, restart, manifest change or scorecard action.

Report back on ops-handoff (database named, the three expected lines, the read-back). Tickets: OPEN-1336, OPEN-978, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
