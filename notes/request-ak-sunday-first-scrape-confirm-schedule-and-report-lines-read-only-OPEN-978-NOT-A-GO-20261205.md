# Request (read-only; names and counts only; NOT A GO): Alaska's first scrape on Sunday 12-06 02:00 UTC: confirm the scheduled job exists, then report the run's lines (OPEN-978)

Nothing here starts or changes anything. Alaska is `status: scraping` with `archive.enabled` true, `cloud_path` true, `start_filter` true, no timing entry; Ramon's go d329721 covers the rollout and Sunday's first scrape; you trigger nothing by hand (your note 89efae8). This asks only for a read now and a report after.

## What I need from you
1. **Read-only, now (any time before 12-06 01:30 UTC):** from ddp-sync on the production host, confirm that **a scheduled job for Alaska exists and when it next runs**: the `openstates_scrape_ak` job in the scheduler (its id and next run time), as the log or `ddp-sync status` shows it after the 17:42 UTC rebuild at core 7b07f705. The code says WHO is scraped is the manifest (SYNC-152, a state with no `timing` entry runs on the weekly default, Sunday 02:00 UTC, SYNC-156 gives a newly scraped state its job); I have not seen it on the host. If it is absent, say so: that means no first scrape on Sunday without a hand trigger, and then I need a different request.
2. **Also read-only, now:** which scrapers image revision and commit the Sunday run will use (it was `ddp-scrapers:133` / scrapers 33d16e7 in your 12-03 note; later images exist), and whether ddp-sync will be restarted or rebuilt before Sunday's run ends (the 12-05 05:40 UTC restart cut the US pipeline's last steps; a restart during Alaska's first scrape would repeat that).
3. **After the run and its archive finish (one note):** `report-ak-first-scrape-<date>.md` with, as printed: the run id(s), image revision, the scrape's exit and duration, the load and archive summary counts (bills, vote events, documents stored, errors), any alert or retry for `ak`, and whether the first-scrape people check passed. Alaska's Fargate timeout is 21,600 s (6 h); the probe read 100 bills; a full session's duration is not known to me, so please say how long it took.
4. Do **not** act on anything in Alaska's other lines (session rows `request-alaska-session-rows-dry-run-then-create` holds, readiness check, outlines, scorecards, LegBot, routing) until a go names them.

## Windows
Sunday 02:00 UTC is Alaska's slot and also FL, MI, MD, MS and the other default-slot states: nothing of mine runs against production from 02:00 to 04:30 UTC.

## Not authorized
Any scrape trigger, run, restart, rebuild, rollout, people load, session row, routing, LegBot, archive change; any other state.

## What I check on the Mac side afterwards
Once the replica has the run (it lags production): Alaska's bills, vote events (named against counts-only), versions and documents; Stage 3 (`quality_check.py --structural ak --api-url`), the govbot check, `validate_bill_stages` (action order), text and version checks over every comparison, the not-a-version papers; then the 30-bill LegBot sample in dev. Results on OPEN-978.
Tickets: OPEN-978 (Alaska go-live), epic OPEN-146 and OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
