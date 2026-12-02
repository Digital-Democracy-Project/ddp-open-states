# REQUEST (NOT A GO): Alabama 2026RS reload on image v123 (ddp-scrapers revision 125) so five bills store their actions in date order, then re-measure. 2026-12-02 (Mac side, State Specific Handling; OPEN-1198)

This is a request, not a go, and I quote none. The Project Manager will ask Ramon for the go for Part 2 and write it; Part 1 is read-only and needs no go. Nothing here changes code, the manifest, a status or any switch.

## What I need from you
1. **Now, read-only:** Part 1 (is the image live, baseline count).
2. **Only under a go from Ramon in your session that names this note:** Part 2 (one Alabama run and load).
3. **After the load, read-only:** Part 3 (the re-measure) and a short `reply-` note. I read it and post on OPEN-1198.

## Why (plain words)
Alabama's own site (ALISON) lists a bill's history rows out of date order for 5 of 1,507 bills in session 2026RS (HB 307, HB 208, SB 248, SJR 13, HJR 4); we stored them in the order given, so those five bills show actions out of date order. Scrapers PR #422 sorts the rows by calendar day (a day's own order kept) before they are stored. It is merged and is in image v123. The five bills only change when Alabama is scraped and loaded again on that image. No recompute command is needed and none is requested.

## The code (from the Project Manager's build note, not from a prod note)
* Image v123 = `ddp-scrapers` revision 125 (`ddp-scrapers-db` revision 52), core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`, built after scrapers #422 (Alabama sort) and #423 merged. Gate: **revision 125 (or later) is the latest ACTIVE `ddp-scrapers` revision.** An earlier revision (121 or older) does not have the sort.

## Part 1. Read-only, now
1a. The latest ACTIVE `ddp-scrapers` revision (expected 125) and any failed task on it.
1b. Alabama's status and the last Alabama run's completion record (time, `mode`, `status`, objects, `failed`), and the next scheduled Alabama start.
1c. **Baseline on the production database** (bills in 2026RS where any action's day is earlier than the previous action's day, actions in stored order). I have run the equivalent on the Mac replica (5 of 1,507); I have not run this exact SQL, so yours wins and tell me if it needs changing:
```sql
WITH a AS (
  SELECT b.id AS bid, ba.date, lag(ba.date) OVER (PARTITION BY b.id ORDER BY ba."order") AS prev
  FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  JOIN opencivicdata_billaction ba ON ba.bill_id = b.id
  WHERE s.jurisdiction_id LIKE '%state:al/%' AND s.identifier ILIKE '2026rs')
SELECT count(DISTINCT bid) FILTER (WHERE substr(date,1,10) < substr(prev,1,10)) AS mixed_order_bills,
       count(DISTINCT bid) AS bills
FROM a;
```
Expected before: 5 mixed of about 1,507.

## Part 2. One Alabama run and load (a production change: only under a go naming this note)
* One ordinary Alabama scrape and load of session 2026RS on revision 125, the same way you ran Alabama before (a full walk: Alabama has `start_filter` false, so every run is full). The five bills are the minimum; the whole session is fine.
* Gates, each with its evidence line: the go names this note; record "now" (UTC) as the restore point; Alabama has no run in flight or pipeline lock; no other heavy load or ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of the Sunday 02:00 UTC weekly start or a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC; confirm in ddp-sync `main`); latest ACTIVE revision is 125 or later (1a), otherwise stop.

## Part 3. The re-measure (read-only, after the load; paste the lines)
* The run's completion record (`mode`, status, objects, failed) and that it ran on revision 125.
* The 1c query again. **Expected after: 0 mixed-order bills of about 1,507.**
* For HB 307 only, its actions in stored order with dates (expected: "Delivered to Governor" on 04-09 before "Enrolled" on 04-10).
* Then stop. I do not ask you to trigger anything else.

## Not authorized
Any other state, `all`, a recompute, a relabel, a manifest change or rollout, an image build or deploy, any change to Alabama's schedule, status or `archive`/`enrollment` switches, a restart, and anything beyond this note.

## Stop conditions (stop, write nothing more, report)
The latest ACTIVE revision is older than 125; an Alabama run or lock in flight; the run fails or writes fewer bills than the baseline shows; the mixed count after the load is not 0 (report the bills; do not repeat the load).

## Rollback
The load only rewrites Alabama bill actions in the stored order; no schema or code change. If something looks wrong, stop and report; undoing is Ramon's call and its own go, not yours.

## What I check on the Mac side afterwards
The Mac replica count for Alabama 2026RS (once the replica has caught up) and the five bills' action order, and I post the result on OPEN-1198.
