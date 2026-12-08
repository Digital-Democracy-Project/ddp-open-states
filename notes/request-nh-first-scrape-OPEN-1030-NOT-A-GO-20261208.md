# REQUEST (NOT A GO): New Hampshire first scrape, ONE whole-session run, once. Step 3 of 3 for New Hampshire. OPEN-1030 (epic OPEN-146). 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** The scrape does not start until a `go-` note quotes Ramon's own words naming New Hampshire and this scrape. Ramon's 12-08 pop-up decision (PM relay): the first New Hampshire scrape is the **whole session, one run, no hard scrape limit since OPEN-477, stall check only**. That fixes the shape of this request; it is not a go. Part 0 is read-only and needs no go.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1, only under a go naming New Hampshire and this scrape, with the people and manifest steps done and read back:** one `POST`, no retry.
3. **Part 2:** a short status note at the hour marks below, and the report in Part 3 at the end. Then stop and wait for `reply-verified-nh-first-scrape`.

## Order
1. `request-nh-people-load-OPEN-1030-NOT-A-GO-20261208`. 2. `request-nh-manifest-advance-OPEN-1030-NOT-A-GO-20261208` (PR ticket OPEN-1403). 3. **This note.** It holds until both are DONE and read back.

## Why (plain words)
New Hampshire has never been stored in production (Mac replica 12-08: 0 bills, 0 people, no session rows). Every later checklist step needs stored data: Stage 3 gates, the govbot check, bill stages, text checks, the LegBot sample, the scorecard steps. The only data so far is a 10-bill probe sample.

## The code (name it in the report)
* **Image:** the **newest ACTIVE** `ddp-scrapers` revision at the go. On 12-08 that is **v157 = revision 154** (db 81, ca 44, core `1db97f92`, registered 15:03Z per the PM), which carries New Hampshire's pacing (#488, 30 requests a minute, merged `420dc08c`), motion rules (#491, merged `fb64ff8d`) and the veto two-thirds rule (#492, merged `27d17d99`). v156 (revision 153) has pacing but **not** #491 or #492.
* **Gate A:** name the active revision and its scrapers commit and prove `git merge-base --is-ancestor` for each of `420dc08c`, `fb64ff8d` and `27d17d99` against it. If any is not an ancestor, **stop**. (Without #488 the site drops us after about 63 requests; without #491/#492 the stored classifications and veto results are wrong and need a rescrape.) I cannot read the image from here; I only have the PM's relay.

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/nh?sessions=2026`
* One call, no `full=true`, **no `skip_people_check`**, no other argument, **no retry**. New Hampshire has no watermark and its scraper takes no `start=` (`scrape.start_filter: false`), so every run walks the whole session.
* `sessions=2026` is the one active session in the scrapers' list (the 2027 entry turns active on 2027-01-06; the 2026 entry then turns off, #477): naming it stops a later flip from changing what this run reads.

## Gates (Part 0 proves each; stop if any fails)
1. People loaded (note 1 done and read back; a 409 from the trigger means stop and report).
2. Manifest rolled out (`nh` is `status: scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true on the host; a 404 "Unknown target" means it is not: stop).
3. No New Hampshire run in flight (a 409 = a run or archive holds the lock = stop; never `skip_people_check`).
4. **Outside the windows (UTC):** not Sunday from 02:00 (next 2026-12-13) or within 20 minutes of it; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 UTC slot. New Hampshire has **no `timing` entry**, so the scheduler will not start a run of its own (SYNC-223): this is the only New Hampshire run. A long run: start on a weekday between 13:00 and 16:00 UTC; it will run across the next night's windows, which is fine for other states (per-state locks, different sites) but the prod agent should say if it sees any contention.
5. Image proven (Gate A) and New Hampshire's LegBot setting is off (`legbot_replica: false`; no LegBot hand-off expected or authorized).
6. Restore point recorded: RDS latest restorable time if readable, else "now" UTC. (Loads are upserts keyed on source ids; there is no data rollback.)

## Expected duration (show it next to the real number)
* **Size:** the probe's own data file `LSRs.txt` (12-08) lists **1,387 bills for 2026: 994 HB, 332 SB, 30 HR, 25 CACR, 6 HCR**; the bulk votes files hold 7,104 sponsor lines. I counted these from the probe's saved response, not from our database (nothing is stored).
* **Pace:** the pacing probe (12-08) made 343 requests in 685 s for its 10-bill sample: a steady 2.0 s gap, no 403/429, no dropped connection. That is about 34 requests, about 68 s, per sampled bill. **I do not know that 34 requests a bill holds across the whole session**: the sample made 273 bill-page and 61 docket requests for those 10 bills, which depends on how the sampler stops. At 68 s a bill the whole session is 1,387 x 68 s = about **26 h**; if the real figure is a third of that it is about 9 h. I will tighten this from the existing request log before the go if you want (a read-only job on my side, no site contact).
* **Limits (Ramon: "no hard scrape limit since OPEN-477, stall check only"):** `cloud_path.fargate.max_wait_seconds` 43200 s (12 h) is **one "still running" alert, not a stop**; ddp-sync stops a run only after **45 minutes with no new task-log line** (`stall_seconds` 2700). The manifest's `scrape.timeout_s` 21600 (6 h) is the Mac wrapper's ceiling; **please state in Part 0 which ddp-sync log line gives a run's real ceiling** (your 12-08 Wisconsin Part 0d answer is the model), because a 6 h ceiling that the Fargate path honoured would cut a 26 h run off. Do not change anything.
* **The honest risk is the site, not the clock:** the legislature's site dropped every connection after about 63 requests at 60 a minute (12-08 probe); 30 a minute got 343 requests through for a 10-bill sample, nothing longer has been tried. A run of thousands of requests is the first real test. If the run ends on the site dropping us, **the run fails and stores what it had**; we learn the limit at the cost of hours.

## Part 0. Read-only reads (now; paste the lines)
* 0a. the active `ddp-scrapers` revision and its scrapers commit (if not readable, say so) and the three ancestry proofs above.
* 0b. ddp-sync: anything in flight; the time of the last job.
* 0c. New Hampshire in production: session rows, bills, vote events, documents (expected none), people (after note 1).
* 0d. New Hampshire's manifest ceilings (`scrape.timeout_s`, `scrape.fargate_max_wait_s`, the shared `fargate.max_wait_seconds`, `stall_seconds`) and the ddp-sync log line that states a run's ceiling when it launches.
* 0e. whether `nh` is a known trigger target once the manifest is rolled out (read-only: do not trigger).

## Part 2. While it runs
One short status note at hours 2, 6, 12 and every 6 h after: still running or not, the last task-log line time, the stall clock, requests or bills done if the log shows it, any 403/429/disconnect lines. Do not restart or retry. If it stops on a stall or a failure: report the last 20 task-log lines (no secrets) and wait for Ramon.

## Part 3. The report at the end
Image revision and scrapers commit; start and end time (UTC); the exit state; counts per table for New Hampshire (bills, vote events, vote lines, sponsorships, documents, versions); the archive result (it follows the scrape); any skipped-bill lines (the scraper's own skip counter) and any 403/429; the real duration next to the estimate.

## Not authorized
A retry; a second run; `full=true`; `skip_people_check`; any other state; a recompute, relabel, backfill, LegBot, scorecard step, session rows, a ddp-sync timing entry or restart; Voatz; any value or secret in a reply.

## What I check on the Mac side afterwards
When the replica catches up: bill, vote and document counts equal your report; Stage 3 (`quality_check.py --structural nh`), the govbot check, bill stages, text checks, version order; the motion classifications and veto results match #491/#492. Then `reply-verified-nh-first-scrape`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
