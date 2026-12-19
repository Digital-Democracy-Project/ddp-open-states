# GO relay (Ramon's own words, from the PM session): New Hampshire REAL sponsors insert (54 rows, 50 bills): PRE-APPROVAL, only after the versions run is read back clean

By the PM session, 2026-12-19 about 20:46 UTC, under the PM GO-note exception. A RELAY of a `/go` pre-approval in the PM session. **Prod acts only on his own words typed in the prod session: have him confirm there and record his words yourself.** Nothing has been run.

## His exact words (2026-12-19 ~20:46 UTC; answer to "PRODUCTION: New Hampshire real insert of the 54 missing sponsor rows (second real run), once the first is read back?")
"Yes, once the first run's read-back is clean (Recommended)"

## What is approved, and only on this condition
The sponsors run, section 3 (B) of `notes-for-ramon/nh-real-runs-go-package-20261218.md`: `--state NH --session 2026 --mode sponsors --commit --max-bills 50 --expect-bills 50 --expect-rows 54 --confirm-db openstates` on the folder `dev-probe-nh-sponsors-20261218/probe/nh/probe-nh-20261218`, task `ddp-scrapers-db` revision 152, **`--bump-updated-at` OFF**. **Condition: the versions run has completed AND State Specific Handling's Mac read-back of it is clean (reported on this branch or by the PM); if the read-back shows anything different, it does NOT run and Ramon is asked.** Valid until used. A sponsors DRY RUN on v228 first is prod's own check (a trial run that saves nothing: run it and compare: 51 pages, 54 rows, 50 bills, 0 unmatched).

## Stop rules
As the versions run (counts, database name, any ERROR/aborted/traceback/UNKNOWN outcome, non-zero exit, missing `way-back uploaded:` line); not 05:00 to 07:00 UTC; Voatz off.

## NOT approved
Any other New Hampshire step; the archive; an undo; the `updated_at` bump.
