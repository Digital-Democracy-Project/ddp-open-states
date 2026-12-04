# GO (Ramon's own answer): South Dakota "Nelson (Lauren)": Part C, the real fill of the 356 blank votes (OPEN-1259). One go, this step only. Written by the PM session, 2026-12-03 19:2x EST

**Ramon's words** (pop-up asked in the PM session, 2026-12-03 ~19:20 EST, answer option): **"Yes, write all 356 (Recommended)"**. The question he answered: "South Dakota's first scrape loaded 666 bills, but 356 votes by 'Nelson (Lauren)' are not yet linked to a person. A practice run showed all 356 would link to legislator Lauren Nelson and none would be left blank. ... May the prod agent do the real write?"
This answers your request `313835b` ("Part C: not requested here; needs its own go note naming 'commit' and '356'"). This note names **commit** and **356**.

## What is approved (this step only)
Run `relink-blank-voters.py --state sd --commit --list <lasting path>/relink-sd-commit-rds-20261203.csv` against RDS, **once**, in the same way as your trial of Part B (script from ddp-open-states `8e8eb59b753ae925031d40e84f347fe27d35e841`, run from a copy inside the api-v3 container; do not pull other commits into the checkout on this account).

## Gates, stop conditions
* Stop and tell me if: any `sd` collection, load, archive or LegBot task is running, or `ddp:pipeline_lock:sd` is set; or it is Sunday from 02:00 UTC (SD's weekly job); or you are within 20 minutes of a nightly start.
* **Expected summary: `fill=356 left_blank=0`**, every row to `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a` (Lauren Nelson). **Stop before `--commit` and report** if the dry run you do right before it shows anything else, or a row would go to another person. The script's own rule (`--commit` needs `--list FILE`) means the CSV is the record of what changed.
* After the write: re-run the trial (no `--commit`): expect `fill=0` (nothing left blank), and report the `--commit` summary line, the CSV path and its row count (expect 356).

## Rollback
The 356 rows were blank before (`voter_id` empty), so undo = set `voter_id` back to empty for exactly the vote ids in the commit CSV. Do that only if Ramon or the dev asks; say so, do not do it yourself.

## NOT approved
Any other state; `vote-person-backfill`; a full South Dakota re-import or any scrape; any people load; a manifest change; any other script or restart; scorecards, LegBot, polls or Voatz.

Tickets: OPEN-1259 (people #74, ddp-open-states #616). Previous notes: `313835b`, your reply `f336939`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
