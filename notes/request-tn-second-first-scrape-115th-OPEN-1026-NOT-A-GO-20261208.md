# REQUEST (NOT A GO): Tennessee's first scrape of the 115th, one run, by hand (the 12-06 attempt failed on a 403 that is now fixed). OPEN-1026, OPEN-1392, OPEN-1394 (epic OPEN-146). 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** It runs only under a `go-` note that quotes Ramon's own words naming Tennessee and this scrape. Part 0 is read-only and needs no go.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1, only under a go naming Tennessee and this scrape:** one `POST`, no retry; report counts; stop on any failure.
3. Then one report note, and stop; I reply `reply-verified-tn-first-scrape`.

## Why (plain words), and a correction of what the plan assumed
* The 12-06 first scrape (`tn-dc32738c2b60`, your report 7972e5b) failed: the bill-list request used plain `http` and got a 403. **That is fixed in the scrapers: #453 (https, merged 12-06 19:10 UTC), plus the guard #485 (merged 12-08 06:25Z, `eb9e54d4`: the run stops if the index page's General Assembly is not the session asked for) and #487 (115th session on, 114th regular off, merged 12-08 06:29Z, `92ef2a3a`). All three are in image v158 / revision 155 (the newest active, per the PM's relay; v155 and later carry #485 and #487).**
* **No Sunday run exists for Tennessee.** The manifest has `tn` at `status: scraping` with **no `openstates_scrape.timing` entry**, and since SYNC-223 the scheduler does not start such a state (ddp-sync `openstates_scrape.py` line 1825 and `scheduler.py` line 750). Earlier remarks of mine and the PM's that "Tennessee's Sunday 12-13 02:00 UTC run is covered" were wrong; Tennessee loads only by a hand trigger under a go. (A timing entry would be a separate ddp-sync change, not part of this request.)
* Tennessee's people are already loaded (Mac replica 12-08: 287 people with a Tennessee membership). The replica has no Tennessee session rows or bills.

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=115`: one call, no `full=true`, no `skip_people_check`, no retry. Session `115` is the one active regular session; the 114th regular session is off (#487), so a plain run would read the same, naming it just pins it.

## Gates (stop if any fails; Part 0 proves each)
1. **Image proven (as in your 12-06 Gate A):** name the active `ddp-scrapers` revision and its scrapers commit and prove `git merge-base --is-ancestor` for `745e1225c` (#453's https change), `eb9e54d4` (#485) and `92ef2a3a` (#487). If you cannot read the revision (you could not on 12-06 either), say so; the go should then name the revision it relies on, from the PM's registration note.
2. **People present:** the Tennessee people count in production (expected about the 287 on the replica).
3. **No Tennessee run in flight** (a 409 = stop).
4. **Outside the windows (UTC):** not Sunday from 02:00 (next 12-13) or within 20 minutes of it; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 UTC slot.
5. Tennessee's LegBot setting is off (`legbot_replica: false`); no LegBot hand-off.
6. Restore point recorded (RDS latest restorable time if readable, else "now").

## Expected size and time (unmeasured; show the real number)
The index page the scraper walks now lists the 115th's pre-filed bills (about 40 on 12-08, from my probe; the number grows with the session). The Tennessee dry scrape in the 12-08 probe read 3 bills in 4.1 s. A run of tens of bills should take minutes; I have no full-size measurement. Limits as for any cloud run: stopped only by a 45-minute stall (`stall_seconds` 2700); the 12 h wait is an alert, not a stop (OPEN-477); `scrape.timeout_s` does not apply on the cloud path (ddp-sync `openstates_scrape.py` 1213-1226 returns before line 1322).

## If the guard fires
The run raises before any bill request if the index's `ga=` is not 115. That is **not a failure to retry**: report the exact exception text and stop; it means the site changed what `year=115` serves.

## Part 0 reads (now; paste the lines)
* 0a. the active `ddp-scrapers` revision and scrapers commit, and the three ancestry proofs (or "not readable").
* 0b. Tennessee people count (as in my WI and NH notes' query) and Tennessee sessions/bills (expected none).
* 0c. ddp-sync: anything in flight; the last job to end.
* 0d. the Tennessee manifest block (status, flags; names and values, no secrets), and that `openstates_scrape.timing` has no `tn` entry.

## Not authorized
A retry; a second run; any other state; `full=true`; `skip_people_check`; a recompute, relabel, backfill, LegBot, scorecard step, session rows, a ddp-sync timing entry or restart; Voatz; any value or secret in a reply.

## What I check on the Mac side afterwards
Bill, vote and document counts equal your report; the guard did not fire; only the 115th stored (no 114 writes); then Stage 3, bill stages, govbot check as the data allows, and `reply-verified-tn-first-scrape`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
