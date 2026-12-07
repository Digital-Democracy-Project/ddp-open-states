# Request (NOT A GO): Georgia, read-only: its scheduled runs since it went live, and one readiness re-read (OPEN-587)

## What I need from you
All three are read-only. Nothing here is a go; no go is assumed or implied.
1. **Georgia's run history since status live (12-05 about 19:50 UTC, your checkpoint 33b092c).** Report every `openstates_pipeline ... jurisdiction=ga` line after that time (the Sunday 12-06 02:00 UTC weekly run, and any other), with its status (`done ... failed=0` or `failed`), the first error line if it failed, the bills loaded per session, and `archived=` true or false. Also report whether the collection task's log has any "reported by get_session_list() but not found in legislative_session" line (the Mississippi trap of 12-06: a weekly run fails if the legislature's own session list holds a name the scraper's list lacks). Also the next scheduled start for `ga` in ddp-sync's timing.
2. **Broker readiness once more:** `manage.py onboard_jurisdiction --iso2 GA --check`, printed as it is. Your last read (ddp-broker-py f1b81e19, 12-04 22:09 UTC) was before Georgia went live and before broker efee31c0. I expect exit 0 with sessions ok (rows 513 to 517: 2023_24, 2023_ss, 2025_26, 2026_ss, 2027_28), session codes ok, people ok, outlines ok, scorecard rules "judged by its vote events" ok.
3. **Count only, same command session:** the number of Georgia bills that LegBot has taken since `legbot_replica` was turned on (zero is expected: LegBot starts only from the archive hook after a scrape that touches documents, and Georgia is out of session).

## Why
OPEN-587 is being re-run against today's code and data. Everything on the Mac side is clean and unchanged since 11-28 (Stage 3 5 of 5, bill stages, text checks, recompute dry run 0 changes). The one thing no note shows is a Georgia scheduled run after the switch-on, which the plan's definition of "switched on" is read against.

## Not authorized
Any manual run or trigger, a retry, a scrape, load or archive, a recompute commit, session rows, any manifest or settings change, a rebuild or restart, `replica_routing` or `legbot_replica` changes, any other state, `all`, and any Voatz or scorecard step (backfill, validate_scorecards and reconcile_scorecards are off the go-live path, Ramon 12-07).

## What I check on the Mac side afterwards
Georgia bill and vote counts per session on the replica against today's numbers (2026_ss 176 bills; 2025_26 5,480; 5,656 together; 9,121 version documents, 987 not-a-version, 1,414 with a comparison), `quality_check.py --structural ga`, and then OPEN-587 lines 16, 17 and 18.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
