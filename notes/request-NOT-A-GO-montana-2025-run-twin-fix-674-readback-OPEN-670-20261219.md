# REQUEST (NOT A GO): Montana, ONE run of the 2025 session by name (so scrapers #674 takes effect on the 2025 votes), with one fixed read-back (OPEN-670)

Written 2026-12-19. Nothing here is a go. Part 0 is read-only and may be answered at any time. **Part 0 may show that no run is needed** (see "Read this first"). Part 2 HOLDS for a go note that quotes Ramon's own words naming Montana session 2025 and this file.

## What I need from you (numbered)

1. **Part 0 (read-only, now):** (a) the first `scraper image:` line and the collector and loader task-definition revisions of your 12-18 Montana 2025 run `mt-c6cbdcdf101f` (started 15:07 UTC), and whether scrapers `dbd2c576` (#674) and `62c7d872` (#675) are ancestors of that scrapers commit; (b) the twin read-back query below on production, and the baselines; (c) the live scrapers image line a task would print now, and nothing in flight for Montana.
2. **If (a) says the 12-18 run already carried #674 and #675:** do NOT run anything. Report the lines and stop; the twin fix is already in effect on the 2025 data and I will explain the numbers (see "Read this first").
3. **If (a) says it did not (or the image line cannot be read):** Part 2, ONE run `POST /ddp-sync/v1/trigger/openstates-scrape/mt?sessions=2025`, **only after a go note**, on an image at or after scrapers `62c7d872` (the PM names the live `<tag>`).
4. After the run: post the lines (Part 5) and the read-back (Part 4), then stop until I post `reply-verified-montana-2025-<date>` (NOT A GO).

## Read this first (what I found while writing this; the PM's expectation may be wrong)

* **#674** (OPEN-670, merged `dbd2c576`, 2026-12-17 21:46 UTC) drops a committee roll call that has voters and **no bill status** when it repeats a roll call **with** a status of the same bill (same meeting, same motion, identical voter positions, **within 10 minutes**). It was written for four bills: HB 257, SB 404, HB 68, HB 860. **#675** (`62c7d872`, merged 2026-12-17 22:08 UTC) skips a repeated bill identifier ("LC 970"). Both are in v222 (`ddp-scrapers:219`, built 12-18 14:03 UTC, after both merges) and in v229 (`3f266ce7`).
* **Your 12-18 run already happened:** Ramon's own words "Yes: run after my gates pass" (`6bbfef0`), ONE `mt?sessions=2025` at 15:07:00 UTC, run `mt-c6cbdcdf101f`, on v222; the resumed archive finished 20:24:40 UTC; 2025 now holds 4,495 bills and 9,235 vote events (your `994ac56`). So if v222 carries #674 (your own gate G2 said it does), **the fix is already in effect on the 2025 session.** The Mac copy agrees: the four named bills (HB 257, SB 404, HB 68, HB 860) hold no same-meeting twin pair today (6, 8, 6 and 9 rows, none grouped by the query below).
* **What remains on the Mac copy is not what #674 removes.** With the fixed query below the Mac copy reads **23 groups / 24 extra rows**: 7 groups (7 extra rows) whose rows are within 10 minutes (identical timestamps on most), and **16 groups (17 extra rows) hours apart** (13 to 19 hours; second and third readings of one bill with the same tally, or a 0.5 to 4 hour gap). #674's 10-minute rule cannot touch the hours-apart groups, so **a 2025 run cannot take them away.** The PM's expected "23 groups / 24 rows go" is therefore not supported by the code; the honest expectation for the 16 groups is "unchanged".
* The earlier Mac read (`datachecks2-MT`, 26 groups / 27 extra rows, 8 of them the committee groups Ramon accepted on 12-18) used a different grouping; I could not reproduce it from the stored columns (every Montana 2025 row has a `#` dedupe key and no bill-action link, so committee rows cannot be told from floor rows by a column). The query below is the one to use for the before and after, so the two reads compare like with like.

If you read (a) and the 12-18 run was on a commit without #674 (or the run's first image line shows an older scrapers commit), the run below is needed. If it carried it, Part 2 is moot and the request ends at Part 0.

## What this does and why (plain words)

Montana stores each committee roll call that the legislature's data returns twice (once with the bill's status, once without). #674 keeps the one with the status and drops the copy, so a committee vote is not shown twice on a bill (data quality only; committee votes never count for scorecards). The fix reaches stored rows only through a Montana run that re-reads the bills; the 2025 session is finished (ended 2025-04-30), so a normal scheduled Montana run (2027 only) never re-reads it. The run is by session name. Tickets: **OPEN-670** (Montana go-live; #674 and #675 are both titled "OPEN-670: ..." — there is no separate ticket for the twin fix; OPEN-1618 is the closed "only bills carry passage" ticket, OPEN-694 the third-reading rule).

## The exact code

* **At or after scrapers `62c7d8728` (#675), which includes `dbd2c576c` (#674).** **No new image is needed.** The PM names the live tag: `<tag>` (placeholder; v222 = `ddp-scrapers:219` and v229 = `ddp-scrapers:226` both carry them; a later image from `main` does too). Read the live tag from the first `scraper image:` line the task prints; do not pin it here.
* **Prove it (Part 0a):** `dbd2c576c05d0c12cfee8bce35be4f729036c223` and `62c7d8728` are ancestors of the scrapers commit the task reports. Stop if not.

## Windows to avoid (UTC; ddp-sync `sync_schedule.yaml` on `main`)

05:00 to 07:00 daily; **Sunday from 02:00** (Montana's own weekly 2027 run and the other weekly states: FL, MI, AK, IA, MD, MN, OK, SD); nightly starts IN 01:30, WA 02:30, USA 03:00, PA 04:00 (to about 11:00); weekly 12:00 starts (Mon MA 10 to 16 h; Tue VA, UT, AR; Wed AZ, NC, NH, TN; Thu LA, NE, WI; Fri AL, GA, SC about 7.3 h; Sat NV, OR). The last 2025 run took 4 h 21 min collection (12-13) and the 12-18 run about 5 h with its archive. **Suggested start: Tuesday to Friday, 07:00 to 14:00 UTC** (the 12-18 go also said "start between 07:00 and 17:00"). A state has one run at a time: a trigger while Montana runs answers 409.

## Gates before Part 2

* A `go-` note quotes Ramon's own words naming Montana session 2025 and this file (the 12-13 and 12-18 gos covered those runs only).
* Part 0a done and showing the commit lacks #674 or #675 (otherwise stop: nothing to run).
* Nothing in flight for Montana; no ddp-sync job in the last 10 to 12 minutes; not inside the windows above; ddp-sync not restarted during the run.
* **LegBot and embedding must not run on 2025 bills** (Ramon's 12-04 rule: LegBot only on current bills; Montana's `legbot_replica` is true). The 12-18 run showed `archiver_triggered_legbot_no_sessions_touched` and `knowledge_base_embedding_run bills=0`; confirm the two code guards (SYNC-243, SYNC-267) are in the ddp-sync build you run. If you cannot say the 2025 bills will not reach LegBot: **STOP and tell Ramon.**
* Restore point: record "now" (UTC; you cannot read the RDS latest restorable time). The run only adds and updates; a restore would be a point-in-time restore on Ramon's words only.
* Voatz off.

## Part 0. Baselines (production, read-only; Mac values in brackets, read 2026-12-19 on the Mac copy; yours win, a difference is a finding)

```sql
-- session ids by identifier (no ids printed or posted)
-- 0a. session 2025 totals
select (select count(*) from opencivicdata_bill where legislative_session_id=:s25) as bills,                    -- [4,495]
       (select count(*) from opencivicdata_voteevent where legislative_session_id=:s25) as vote_events,          -- [9,235]
       (select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
         where v.legislative_session_id=:s25) as person_votes;                                                  -- [472,791]
-- 0b. same-voter-twice pairs in 2025 (your own stop-rule count) -- [0]
select count(*) from (select p.vote_event_id, p.voter_id from opencivicdata_personvote p
  join opencivicdata_voteevent v on v.id=p.vote_event_id
  where v.legislative_session_id=:s25 and p.voter_id is not null group by 1,2 having count(*)>1) x;
-- 0c. 2027 must not move: bills [4,915 on the Mac; yours 4,904 at 12-18], vote events [0]
select count(*) from opencivicdata_bill where legislative_session_id=:s27;
select count(*) from opencivicdata_voteevent where legislative_session_id=:s27;
```

where `:s25` and `:s27` are `select s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id where j.id like '%state:mt/%' and s.identifier='2025'` (and `'2027'`).

### The fixed twin read-back (same text before and after; tested read-only on the Mac copy on 12-19)

```sql
with sid as (select s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
             where j.id like '%state:mt/%' and s.identifier='2025'),
ev as (select v.id, v.bill_id, v.organization_id, v.start_date, v.motion_text,
              coalesce((select string_agg(c.option||'='||c.value, ',' order by c.option)
                        from opencivicdata_votecount c where c.vote_event_id=v.id),'') as tally
       from opencivicdata_voteevent v
       where v.legislative_session_id=(select id from sid) and v.bill_id is not null),
g as (select bill_id, organization_id, left(start_date,10) as day, motion_text, tally, count(*) as n,
             extract(epoch from (max(start_date::timestamptz)-min(start_date::timestamptz))) as gap_s
      from ev group by 1,2,3,4,5 having count(*)>1)
select count(*) as twin_groups,
       coalesce(sum(n-1),0) as extra_rows,
       count(*) filter (where gap_s<=600) as groups_within_10min,
       coalesce(sum(n-1) filter (where gap_s<=600),0) as extra_within_10min,
       count(*) filter (where gap_s>600) as groups_over_10min,
       coalesce(sum(n-1) filter (where gap_s>600),0) as extra_over_10min
from g;
-- Mac copy, 12-19:  23 | 24 | 7 | 7 | 16 | 17
```

(A "twin group" = rows of the same bill, same chamber organization, same calendar day, same motion text and the same tally. No names, no ids are posted: counts only.)

Also report the four named bills' row counts in session 2025 (HB 257, SB 404, HB 68, HB 860): `select b.identifier, count(*) from opencivicdata_voteevent v join opencivicdata_bill b on b.id=v.bill_id where b.identifier in ('HB 257','SB 404','HB 68','HB 860') and v.legislative_session_id=:s25 group by 1;` [Mac: HB 257 6, HB 68 6, HB 860 9, SB 404 8].

## Part 2. The run (HOLDS for a go; only if Part 0a says it is needed)

ONE `POST /ddp-sync/v1/trigger/openstates-scrape/mt?sessions=2025`: no `full`, no `skip_people_check`, no retry, no other argument (the shape of your 12-13 and 12-18 runs). It does not touch the 2027 session. Report the run id and first image line at once.

## Part 4. Expected after (production's report wins)

Re-run 0a, 0b, 0c and the twin read-back.

* **Totals:** bills 4,495 (not below baseline); vote events not below baseline (9,235 on the Mac; if the baseline already includes the fix, **unchanged**); same-voter-twice pairs **0** (stop above 11, as in the 12-18 go); **2027 bills and vote events unchanged** (0 vote events).
* **Twin read-back:** the PM's expectation is 23 groups / 24 extra rows removed. **My expectation from the code:** `groups_within_10min` falls (from 7 toward 0) **only if the baseline was taken before #674 took effect**; `groups_over_10min` stays **16 groups / 17 extra rows** (hours apart, outside the 10-minute rule). If your Part 0 baseline already reads about 23 / 24 with the same 7 / 16 split on production, the fix is already in effect and the run changes nothing: then do not run it.
* The four named bills show no same-meeting twin pair (HB 257, SB 404, HB 68, HB 860).
* The 8 committee groups Ramon accepted on 12-18 (`c35116`, "Accept as is") are not to be removed or counted as a failure.

## Part 5. What to report (exact lines)

The `openstates_pipeline` end line (`status`, `sessions`, `failed`, `duration_seconds`, `archived`), the first `scraper image:` line, the loaded counts for session 2025, the archive line and the follow-up lines (`archiver_triggered_legbot_...`, embedding), any alert or retry, the re-run baselines with output, the twin read-back output, and any `ERROR` or `Traceback`. Post a `done` note with the end time.

## STOP rules (post the numbers, no retry, no restore)

A task image older than `62c7d872`; a 401, 403, 429, challenge or "giving up" connection error; a failed task; a run past 8 hours; vote events or bills below baseline; same-voter-twice pairs above 11; any 2027 change; a session other than 2025 written; **any LegBot or embedding work on 2025 bills**; a 409; ddp-sync restarted during the run.

## Rollback

The run updates rows by their keys; it deletes nothing outside the bills it re-reads (`sweep_import: false`). There is no data rewrite to undo and none is needed for 2027 (untouched). A restore needs Ramon's own words (point-in-time restore from the "now" you record). I ask for none.

## Not authorized

Any other state or session (not 2027, not `full`); a second run or a retry; a recompute, relabel, refresh, people load or refresh; deleting any stored vote; the scorecard steps below; manifest, routing, `legbot_replica`, status, timing, Voatz; an image build, deploy or restart; the Montana counted-vote rule for failed second readings (Ramon's question A in `datachecks2-MT`; unanswered, nothing built).

## What I check on the Mac side afterwards

The same four numbers, the fixed read-back, 0a to 0c, and the four named bills, against your report; Stage 3 (`quality_check.py --structural mt`); the 2027 counts unchanged; no LegBot activity for the 2025 bills. Then `reply-verified-montana-2025-<date>` (NOT A GO).

## Scorecard steps: **NOT part of this request** (separate production steps, each Ramon's own separate go)

Listed only so nobody reads them into this note. Not asked, not authorized here:

1. `backfill_eligible_for_scorecard` for Montana (only if labels or rules change after bills are tracked; a production write).
2. `validate_scorecards` for Montana (a quality check, not a go-live gate; Ramon 2026-12-07).
3. A scorecard rebuild after any change to Montana's counted list (today approved: 1,849 bill-chambers on 1,012 bills; the 131 bills killed on a failed second reading stay uncounted unless Ramon answers "Yes, count them").

Tickets: OPEN-670 (Montana go-live; #674 and #675 live there), OPEN-694, OPEN-1618; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
