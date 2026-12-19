# GO relay (Ramon's own words, from the PM session): New Hampshire REAL versions insert (231 bills)

By the PM session, 2026-12-19 about 20:45 UTC, under the PM GO-note exception. A RELAY of a `/go` pop-up answer in the PM session. **Prod acts only on his own words typed in the prod session: have him confirm there and record his words yourself.** Nothing has been run.

## His exact words (2026-12-19 ~20:45 UTC; answer to "PRODUCTION: New Hampshire real insert of the missing text links (first of two real runs)?")
"Yes, run it now under the stop rules (Recommended)"

## What is approved
ONE launch (single run, not staged) of the New Hampshire REAL versions insert, section 3 (A) of `notes-for-ramon/nh-real-runs-go-package-20261218.md` (UPDATE 2026-12-19 late): one-off cloud task on **`ddp-scrapers-db` revision 152 (v228)**, runner `nh-insert-task.py`, the four trial folders, `--state NH --session 2026 --mode versions --commit --max-bills 231 --expect-bills 231 --expect-versions 642 --expect-links 1131 --confirm-db openstates`; **`--bump-updated-at` OFF**; no `--list` given (the runner adds its own way-back list); prod records the database restore point first. The v228 trial matched exactly (run `nh-trial-v228-201739`: 232 pages, 1 not read (HR 48), 231 bills, 642 versions, 1,131 links; `preflight.ok` first).

## Stop rules (any one = stop, report, no retry, no second launch)
Counts different from the above; a database name other than `openstates`; any 'not read' line other than HR 48; any ERROR, aborted, database error, traceback or UNKNOWN outcome; a non-zero exit (3 = the way-back was not saved: tell Ramon at once, rows may be written); the `way-back uploaded:` line missing after the commit. Not 05:00 to 07:00 UTC. Voatz off.

## NOT approved
The sponsors run (a separate pre-approval, relay below); the archive step that stores the text behind the links; any undo (`undo.sql`) run; any LegBot action (NH's 2026 hand-off question stays open and is not part of this).

## After
State Specific Handling does its Mac read-back (bills with no version 232 -> 1; versions 2,343 -> 2,985; links 2,344 -> 3,475; the 2026-filtered fingerprint `4ee683a054fb` unchanged).
