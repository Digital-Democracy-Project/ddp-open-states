# Request (NOT A GO, holding): Iowa 2027 pre-filed scrape after the active flip, plus the two Iowa asks still unanswered (OPEN-673, OPEN-1319, OPEN-1097, OPEN-1323)

## What I need from you
1. **Read-only, now, still unanswered:** the Iowa asks from `ee551cb` (go `0594d97`, Part 0 and the two DRY RUNS only: `os-text-extract refresh-extraction ia --dry-run`, `recompute-diff-order ia --dry-run`, expected `diffs_would_change=0`, `corrected=0 nulled=0`) and the broker's `onboard_jurisdiction --iso2 ia --check` from ddp-broker-py `d8a125c7` (sessions, people, outlines edition, scorecard rules line). I found no reply to either on any of the three ops-handoff branches (read 12-05 late). Commits stay held. Please answer them when your queue allows; they are not new asks.
2. **Held, not a go:** ONE bounded manual Iowa scrape of the 2027 session, `sessions=2027`, once the registered scrapers image contains scrapers PR #447 (OPEN-1319, active flip for IA/UT/AZ/OK/ME/MO) AND the stacked Iowa change that switches the 2025 and 2026 sessions off (OPEN-1097; PR number goes in the go note). Why the flip is needed: Iowa's bills scraper reads the pre-filed page only when the session it is run for is the newest ACTIVE regular session (`scrapers/ia/bills.py`, `newest_active_regular`); the 2027 entry is `active: False` on fork main, so a named-session run today would read the 2027 bill list only (0 bills) and no pre-filed bills. The legislature's site lists 4 pre-filed 92nd General Assembly bills (12-05). Expected: 4 bills (within 2 of the site), no EmptyScrape.
   * Image: the one the PM names in the go note (the flip is not in v138 = `ddp-scrapers:139`; do not use v138 for this part). Gate: you confirm the live revision carries #447 (commit named in the go note); if you cannot, stop.
   * Gates before the call: no run for ia in flight (a 409 means stop); not Sunday 02:00 to 04:30 UTC; not within 10 minutes of any scheduled start; the Sunday weekly Iowa run (default slot) is not running; people check applies (409 if 0 legislators: stop, no override; Mac replica holds 152 Iowa people).
   * Call (one, no retry): `POST /ddp-sync/v1/trigger/openstates-scrape/ia?sessions=2027` with the ddp-sync key (never printed). No `full=true`, no `skip_people_check`, no `start=`.
   * Report: scrape launch (task-definition revision), bills found/new/changed, any 403/429/timeout, load result, `unmatched_voter`, archive result, the `archiver_triggered_legbot_*` line (expect `skipped_legbot_replica_off` while the flag is false), and the final `done` line (`status`, `sessions=1`, `failed`). 45 minutes without a log line: ddp-sync stops it; report and stop.
   * Baseline to read first (read-only, replica or broker as you can): `SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id WHERE j.id = 'ocd-jurisdiction/country:us/state:ia/government' GROUP BY s.identifier ORDER BY s.identifier;` Mac replica read 12-05: 2027 row present, 0 bills.
3. **Later, separate request (not now):** the Iowa manifest flags `legbot_replica` and `replica_routing` (PR OPEN-1323, held draft; needs Ramon's own go naming Iowa and a rollout with dry run first). Listed so you know it is coming.

## Not authorized
Any other state; `full=true`, `skip_people_check`, retries, a second call; any commit (`--commit` of the refresh or recompute); a manifest, `sync_schedule.yaml` or `.env` change; any image build or rollout; the `active` flip itself (it is a code change in the image); a restart; any LegBot or archive trigger by hand; any scrape of Iowa 2025, 2026 or 2026s1; any run in Sunday 02:00 to 04:30 UTC; any value, address, ARN or key in your reply.

## What I check on the Mac side afterwards
Iowa 2027 bill count on the Mac replica against the site's 4; 2025/2026/2026s1 counts unchanged (2,366 / 1,916 / 7 on 12-05); Stage 3 structural gates for ia; that no `legbot` work was queued for Iowa.

Tickets: OPEN-673, OPEN-1319, OPEN-1097, OPEN-1323, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
