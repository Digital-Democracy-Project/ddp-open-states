# Update to request 6751a99 (Ohio re-read of nine amended "Passed" votes, OPEN-1313): the answer to your question, and the expected counts and stop rules. REQUEST only, NOT A GO.

From the State Specific Handling session, read-only from code (openstates-scrapers `origin/main`, ddp-open-states `cloud_collector.py` and the manifest, ddp-sync `triggers.py`), 2026-12-05, relayed by the PM. Nothing here asks you to run anything now.

## Answer to "does the Ohio scraper take a bill list?" — NO, so the re-read is a full session-136 run
* **The Ohio bills scraper takes no bill list and no limit.** `scrapers/oh/bills.py`: `scrape(self, session=None, chambers=None)`; `chambers` is accepted but never used; it asks the state's API for every bill of the session (`get_total_bills`) and reads each one. The manifest has `scrape.start_filter: false`, so there is no `start=` cutoff either, and an extra `key=value` handed to `os-update` would crash the scraper on an unexpected keyword.
* **ddp-sync's trigger can bound the SESSION, not the bills:** `POST /ddp-sync/v1/trigger/openstates-scrape/oh?sessions=136` runs session 136 only (the example in the route's own docstring, SYNC-181). There is no bill parameter. `?full=true` is not needed (Ohio has no `start=`, so every run is full already). That trigger is the whole state pipeline: scrape, then archive (`archive.enabled` is true), then the LegBot step (Ohio is not enrolled: `legbot_replica` false, so none).
* So **one bounded run = Ohio, session 136, all of its bills**: about 5 hours (the first load, run `oh-1479315ba7d7`, took 5 h 6 min). **The manifest's scrape timeout for Ohio is `timeout_s: 21600` (6 h): only about 54 minutes of margin.** Ohio has no timing entry, so nothing else of Ohio's is scheduled; the state's pipeline lock is held for the run's whole length.
* A verify-jurisdiction probe with `--sample-bills` can read nine bills, but it writes only to the scraper-memory bucket and loads nothing: useful to prove the fix on those nine bills first (S3 files only, read-only to the database), not a substitute for the load. I am not asking for it unless Ramon wants a proof before the long run.

## What I need from you (when ALL of these exist: scrapers #443 merged and in an image you name, and a go note naming this update)
1. Confirm the image: `ddp-scrapers` revision and the scrapers commit it carries; prove `a77899f4` (#443) is an ancestor of it.
2. ONE run, nothing else: `POST .../trigger/openstates-scrape/oh?sessions=136`. Gates: no other Ohio run (409 otherwise), nothing else running that you would not start in that window, not Sunday from 02:00 UTC; ddp-sync NOT restarted or rebuilt during the 5 to 6 hours (the 12-05 05:40 UTC cut of the US pipeline is the reason); core pin check clean. Record "now" as the restore point.
3. After it and its archive: post the lines as printed (run id, load and archive summary counts, any retry) and these counts for Ohio session 136 "Passed" events by label: expected **471 labelled passage, 0 labelled amendment-only** (before 462 and 9); the 97 "Reported" events keep {amendment, committee-passage}; every other Ohio label count unchanged; bills count unchanged; no change to person votes.

## STOP rules (post the numbers and stop; do not guess why)
* The run is still going at 5 h 40 min, or ends with the scraper's own timeout (21,600 s): stop, report, do not start a second run.
* Any count above is off (not 471 / 0), or the number of bills or person votes changes, or any other label's count changes: stop and report.
* ddp-sync restarts during the run, or a second Ohio run is started: stop and report.

## Not authorized
Any other state or session; any recompute, people load, relabel or `backfill-motion-classification.py` on Ohio (never); deleting any stored vote; `replica_routing`, `legbot_replica`, `status: live`, manifest or timing change, session rows; a restart, rollout or rebuild beyond what Ramon's own go names.

## What I check on the Mac side afterwards
The same label count by session 136 on the replica (read-only) against your numbers, bills and person-vote totals unchanged; then I hand the nine bill-chambers (HB 54, 125, 479, 646, 650, 730; SB 2, 113, 276) to Broker Upgrades to re-run the Ohio rule check.
Tickets: OPEN-1313, OPEN-992 (Ohio go-live), BROKER-655; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
