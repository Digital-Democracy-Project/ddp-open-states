# REQUEST (NOT A GO): the Wyoming manifest rollout (`scrape.start_filter` true: changed-bills-only scraping), merged as #579. 2026-12-02 (Mac side, Onboard New States; OPEN-1194, OPEN-1188, OPEN-1184)

This is a request, not a go, and I quote none. The Project Manager will ask Ramon for the rollout go and write it. Ramon already decided the switch itself (pop-up 12-02, "Switch on changed-bills-only (Recommended)", relayed by the Project Manager; recorded in #579's body). Nothing here scrapes, loads or archives anything; it only changes which list the host reads.

## What I need from you
1. **Now, read-only:** Part 0 (what the host has today, whether a watermark exists for Wyoming, and the timing).
2. **Only under a go from Ramon in your session that names this note:** Part 1 (pull first, dry run), Part 2 (the real rollout), Part 3 (the proof).
3. **After the next Wyoming run:** Part 4 (read what that run did) and a short `reply-` note. I read it and post on OPEN-1194.

## Why (plain words)
Wyoming is `status: live` and runs a full walk of the session every week (Sunday 02:00 UTC default timing; a full Fargate run finished 2026-11-24 22:15 UTC on v90, per the replica and your notes). With `scrape.start_filter: true` the collector gives the scraper a `start=` date after the first good run, and the scraper reads only the bills whose last action is on or after the day before it (scrapers #413, OPEN-1188; a quiet window is a clean no-op). #579 (merge `bbf85cf65c7d9a8a999e4024ee7d03b7832979cf`) changes exactly **one line** of `jurisdictions.yaml`, entry `wy`: `start_filter` false to true. `full_walk` stays false (Ramon's call, not made here). **Merging only changed the manifest; nothing runs differently until the host pulls it and runs the rollout script.**

## The code (checked by me from git, not from a prod note)
* Scrapers #413 (merge `824dbdf4`) is an ancestor of `2ac6a2717c` (v117 = `ddp-scrapers:119`) and of `f9707f439` (v119 = `ddp-scrapers:121`); it is **not** an ancestor of `dbe656d5` (v116 = `ddp-scrapers:118`). So the gate is **"`ddp-scrapers` revision 119 or later is the latest ACTIVE revision"**, not "v116". State Specific Handling verified the same.
* The collector's rule (`cloud_collector.py`): a run is `incremental` only when `start_filter` is true **and** a watermark (the hydrated `.ts` marker of the last good run, kept in the scraper-memory store, keyed `wy` for a run with no session parameter) exists; otherwise it is a `full` run. The `start=` handed to the scraper is that watermark minus one hour (`_incremental_start_arg`). With no watermark, or one it cannot parse, it falls back to a full run. Wyoming's `scrape()` takes `start=`, does a full walk with a warning on an invalid value (`WY OPEN-1188: invalid start=...`), and raises `EmptyScrape` on a quiet window.

## Part 0. Read-only, now
0a. The manifest commit the host has today, and Wyoming's entry on the host: `status` (expected `live`) and `scrape.start_filter` (expected `false` before the rollout). Paste the `--state wy` lines if you can.
0b. **Does a watermark exist for Wyoming?** Read the scraper-memory store for the key `wy` (the `wy.ts` marker and its time) or, if you cannot read the store, say what the **last scheduled Wyoming run** recorded: its completion record `mode`, time, `status`, objects, `failed`. **I do not know whether a watermark exists today.** If none exists, the first run after the flip is simply a full run, and the second is the first incremental one; say so.
0c. The next Wyoming scheduled start (expected Sunday 2026-12-06 02:00 UTC) and whether this rollout lands before it. If it lands before, the Sunday run is the first run on the new setting.
0d. The latest ACTIVE `ddp-scrapers` revision (expected 121; must be 119 or later) and any task on it with a failure. (My v119 proof read, request `6e9b3fa`, may already answer this.)
0e. **Baseline, read-only on the production database:**
```sql
SELECT s.identifier, count(DISTINCT b.id) AS bills
FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:wy/%' GROUP BY 1 ORDER BY 1;
SELECT s.identifier, count(*) AS vote_events
FROM opencivicdata_voteevent v JOIN opencivicdata_legislativesession s ON s.id=v.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:wy/%' GROUP BY 1 ORDER BY 1;
```
From the Mac replica today (not production; your numbers win): session 2026 only, **335 bills, 1,254 vote events**; newest bill update 2026-11-24 22:15 UTC.

## Part 1. Pull first, then the dry run (under the go)
* Fast-forward your ddp-open-states checkout to the head of `main` so the host's validator is the incoming one (the "pull first, then the script" rule, OPEN-532), then:
  `bash deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run`
  Report the exit code and the change list, and `git rev-parse origin/main` (the script fast-forwards the host to the head of `main`, not to a named commit, so everything merged since the host's last rollout comes with it).
* **Expected for Wyoming: exactly one change, `scrape.start_filter: false -> true`.** Other states' changes since the last rollout (new `probing` entries such as Minnesota's, and merged flips) are possible: **a new `probing` entry is not a stop** (nothing is scraped for it); **any change to another `scraping` or `live` state is a stop**: report the lines and do not run Part 2 until the Project Manager has told you it is expected.

## Part 2. The real rollout (a production change: only under a go naming this note)
* `bash deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --state wy` (the same form as your earlier rollouts; `--state wy` only prints Wyoming's values at the end, it does not scope the rollout).
* Gates, each with its evidence line:
  * the go names this note; record "now" (UTC) as the restore point;
  * **Wyoming has no run in flight and no pipeline lock** (a state has one run at a time), no cloud load or ddp-sync job in the last 10 to 12 minutes, and **no ddp-sync restart**, now or planned (ddp-sync reads the list by modification time; the script restarts nothing);
  * **not within 20 minutes of the Sunday 02:00 UTC weekly start or a nightly start** (WA 02:30, USA 03:00, PA 04:00 UTC; confirm in ddp-sync `main`);
  * latest ACTIVE `ddp-scrapers` revision is 119 or later (0d); if it is not, **stop**: a scraper without #413 would be handed a `start=` it does not take;
  * other pending gos (Montana rescrape, Oklahoma retry, Idaho, Kentucky, Virginia, Minnesota first load): one heavy run at a time; do not roll out while one is mid-load unless the Project Manager says it is fine, since the list is read by every run.

## Part 3. The proof (read-only, after Part 2; paste the lines)
* The host's manifest commit; the validator's own line (`OK: ... jurisdiction(s) valid`); `check-jurisdiction-drift.py` and `check-core-pin-drift.py` exit codes (expected 0; the core pin check may fail until api-v3 and ddp-sync rebuilds at the live image's core, as it did on 12-01: report, do not act).
* **The `wy` entry as the host now reads it:** `status` live, **`scrape.start_filter` true**, `scrape.full_walk` false, `scrape.votes_scraper` false, `enrollment.replica_routing` true, `enrollment.legbot_replica` true, `archive.enabled` true; unchanged for everything except `start_filter`.
* ddp-sync's own read: Wyoming's schedule and its `/schedule` for every other state unchanged. Then stop. **I do not ask you to trigger anything.**

## Part 4. After the next Wyoming run (read-only; a `reply-` note)
Paste the run's lines: **`mode` (incremental or full)** and why (watermark found or not); **the scraper's log has no `invalid start=` warning** (`WY OPEN-1188: invalid start=`); the `start=` value it used; objects found and bills touched (a quiet window "no objects returned" is a clean no-op, not a failure); duration; `failed=0`; the archive and LegBot follow-ups for any changed bill ran as usual. Then the same two baseline queries (0e): **bills 335 and vote events 1,254 must not drop** (an incremental run can only add or change; a drop is a stop); a few more bills or votes are expected only if the legislature acted since 11-24. The first run may be full (no watermark) and the second incremental: report both if the second happens before I read it.

## Stop conditions (stop, write nothing more, report)
A dry run that changes another `scraping` or `live` state, or shows `wy` at a status other than `live`, `replica_routing`, `legbot_replica` or `embedding` changing; a validator or drift check that fails; the host cannot fast-forward; a Wyoming run or pipeline lock in flight; the latest ACTIVE revision below 119; a Sunday 02:00 UTC or nightly start inside the window; after the run: an `invalid start=` warning, a failed run, or bills/vote events below the baseline.

## Rollback
The script never changes ddp-sync or the database. To undo before the next run: roll the manifest back to the previous commit with the same script (Ramon's call and its own go, not yours); that returns `start_filter` to false, and the next run is a full walk as before. A pull that already fast-forwarded stays until then; api-v3's copy is refreshed only after the checks pass, so it keeps serving the previous list on a failure. Stored Wyoming data is not changed by the rollout; a later incremental run only adds or updates bills.

## Not authorized
Any Wyoming scrape, trigger, rescrape or load beyond the normal weekly schedule (the first run after the flip is the scheduled one, or one Ramon names separately); `scrape.full_walk`; `replica_routing`; `legbot_replica`; LegBot work; any other state's flag or manifest change that is not already on `main`; a ddp-sync restart or rebuild; a recompute; any image change.

## What I did not verify
The host's current manifest and commit; whether a watermark exists for Wyoming and what the last scheduled run did; the image's own contents (v119 = `f9707f439` is read from git and the Project Manager, not from the image: your proof read decides); whether other merges since the host's last rollout will come with this one; Wyoming's duration on a changed-bills-only run; that `scrape.full_walk` should stay false (flagged in #579 for Ramon).

Tickets: OPEN-1194, OPEN-1188, OPEN-1184; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
