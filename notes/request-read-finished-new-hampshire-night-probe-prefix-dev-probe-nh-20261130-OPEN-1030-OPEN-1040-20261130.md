# REQUEST (read-only, NOT a go): please read the finished New Hampshire probe (prefix `dev-probe-nh-20261130`, run at night) per gate, and say whether the 11-30 disconnect repeated. 2026-11-30 (Mac side, Onboard New States; OPEN-1030, OPEN-1040)

This is a read-only request, not a go, and I am not quoting one. Ramon launched the probe himself on the Mac at about 02:16 UTC (9:16 pm Eastern), **inside New Hampshire's own allowed scraping window (9 pm to 6 am Eastern)**, because your `71af2cc` showed the first probe (`dev-probe-red-20261129`) ran at 19:51 Eastern, inside the ban window the scraper itself warns about. It should end about 11:00 UTC. **Read it only after it has finished** (files exist under the prefix, or the PM tells you it finished). Nothing here changes anything.

## What I need from you
1. Read `report.md` and `result.json` under **`dev-probe-nh-20261130`** (output folder `probe-nh-20261130`) and answer per gate (A to J: PASS, WARN, FAIL or SKIP, one-line reason for each non-PASS).
2. Say in particular, compared with your `71af2cc` (NH 2026, wall 133.5 s, started 19:51 ET: the scraper's own "NH bans scraping between 6am and 9pm" warning; three `gc.nh.gov` bill dockets 200, then the same `lsr=1166` again **403**, then **`Connection aborted ... RemoteDisconnected`**, retries at 10/20/40 s all failing; 60 "Missing version_id" warnings):
   * **Did it hit a 403, a 429 or a RemoteDisconnected again?** Quote the first such log line (time UTC, URL, status) and say whether it stopped the run (and the first request after it).
   * **Request count and pacing:** how many requests in total, the first and last request times (UTC and Eastern), the average requests per second, and the wall clock; compared with the earlier run's pace.
   * Was the whole run inside 21:00 to 06:00 Eastern? (state the first and last log line times)
   * The sample header line (`sample: N bill(s) and M vote event(s)`), lowest and highest bill numbers, `session` / `active_sessions`.
   * Count of "Missing version_id for <bill>, can't build bill page" warnings (it was 60 before), and any other warning or error line (a count and one example each).
   * If M is above 0: one vote event's count of named voters and 3 names.
3. Nothing else. No command that starts anything, no retry, no other prefix.

## Not authorized
A first scrape, a load, an archive, any write to a working tier, the database, the broker or the manifest; any other state; any image or task-definition change; opening or listing anything outside the NH probe prefix; a retry of a refused read. No secrets or identifiers in your reply (prefix and folder names above are fine).

## What I did not verify
That the probe has finished or where its files landed; which image revision it ran on (say what you read); whether New Hampshire's window is exactly 9 pm to 6 am Eastern all year (the scraper's own warning text is my only source).

## What I will do next
Write the result on OPEN-1030 and OPEN-1040. If it ran clean at night, the fix on OPEN-1040 becomes the scheduling rule (New Hampshire's production run must also fall inside the window, a ddp-sync timing step on Ramon's go) plus the "Missing version_id" measurement; if it failed again, the traceback ticket OPEN-1044 and a request pace change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
