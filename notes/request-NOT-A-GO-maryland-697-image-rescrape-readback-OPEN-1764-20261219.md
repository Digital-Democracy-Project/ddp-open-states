# REQUEST (NOT A GO): Maryland, ONE rescrape on the scrapers image that carries #697, then a read-back of the stored passage-vote dates (OPEN-1764, OPEN-674)

Written 2026-12-19. Nothing here is a go. Part 0 and Part 1 are read-only. The image is the PM's; the rescrape (Part 3) HOLDS until a `go-` note quotes Ramon's own words naming Maryland and this file. **Maryland stays NOT green until the read-back (Part 5) passes.**

## What I need from you (numbered)

1. **Part 0 (read-only, now):** the baselines below (exact SQL), the Maryland manifest values as the host reads them, and what is scheduled or running for Maryland (see "Is the scheduled Sunday run the rescrape?").
2. **Part 1 (read-only, when the PM posts the image tag in an `update-` note):** prove the launched image carries scrapers `2640fc8b` (PR #697) as an ancestor; print the first `scraper image:` line and the live revisions.
3. **Part 3 (HOLDS for a go):** ONE `POST /ddp-sync/v1/trigger/openstates-scrape/md?full=true&sessions=2026,2026s1` (the shape of your 11-24 and 11-25 Maryland runs: `20261124-0950-prod-agent-md-people-5b-started-ms-answers` and `20261125-2228-prod-agent-golive-five-states-rolled-out-nv-done-part4b-started`; the votes scraper runs in the same collection, `votes_scraper: true`). No retry, no other argument.
4. **Part 4:** after the run and its archive, post the exact lines (Part 6) and the read-back (Part 5). Then stop until I post `reply-verified-maryland-697-<date>` (NOT A GO). **Broker Upgrades (BU) then runs the broker-side checks below; none is yours.**

## What this does and why (plain words)

Maryland's roll-call PDFs print two dates: the **Calendar Date** (the day the vote was taken, the day the bill page's action line shows) and the **Legislative Date** (the legislative day it belongs to, days or weeks earlier). The scraper stored the Legislative Date, so only **21 of 2,448** stored 2026 passage votes carry the day of the bill's own third-reading action; 2,247 are early (1,302 are dated before the bill's own second reading) and 180 late (OPEN-1764, `datachecks2-MD-20261219`). Tallies and results are right; only the dates are wrong. Scrapers #697 (merged `2640fc8bea49b2e4da21990b801b7c5df820235a`, 2026-12-19 22:30 UTC) stores the Calendar Date (the Legislative Date only if a PDF prints no Calendar Date, with a logged warning). Stored votes change only through a new image and a Maryland rescrape.

Who reads the vote date downstream (so the date matters beyond looks): the broker matches a vote to a same-day bill action by date for the counted-vote rule (`motion_eligibility.py`), skips a vote older than the age limit by its start date in the bill-event check (`bill_events.py`), and shows the date on the legislator profile. Tickets: OPEN-1764 (the fix), OPEN-674 (Maryland go-live), epic OPEN-536.

## The exact code

* **Scrapers:** fork `main` at or after `2640fc8bea49b2e4da21990b801b7c5df820235a` (#697; head `8e56d9e1`). Current fork `main` is `5384d4d99` (also carries #692 Ohio and #698 Arkansas: the same image serves `request-NOT-A-GO-ohio-692-image-rescrape-readback-OPEN-1754-20261219`).
* **Image tag:** `<tag>` (placeholder). **The PM's session picks the tag and registers the task definitions** with `deploy-scrapers-image.sh`; the PM posts the tag, core pin and revisions in an `update-` note naming this request. **Do not start Part 3 until that note exists.** Today's newest image v229 (`ddp-scrapers:226`, `-db:153`, `-ca:116`, scrapers `3f266ce7`, your `e554c1e5`) does NOT contain #697.
* The change is in `scrapers/md/votes.py` only (`scrape_vote`); the vote's dedupe key is the roll-call PDF address and is untouched.

## Is the scheduled Sunday run the rescrape? (answer in Part 0)

Maryland has an explicit timing entry: weekly, Sunday 02:00 UTC. A scheduled run on a live image that carries #697 walks Maryland's bills and votes too (`start_filter: false`: every run reads everything) and would re-date the votes of the sessions it covers. **Tell me which sessions a scheduled Maryland run covers** (the sessions the image marks active; I expect 2026 and not necessarily 2026s1, whose 32 votes include the veto-override roll calls). If the first scheduled run on the new image covers both `2026` and `2026s1`, **that run is the rescrape**: do not also trigger one, report its lines, and I compare. If it covers only `2026`, the manual run with `sessions=2026,2026s1` is still needed for the 32 votes of `2026s1`.

## Windows to avoid (UTC; ddp-sync `sync_schedule.yaml` on `main`)

05:00 to 07:00 daily; **Sunday from 02:00** (Maryland's own weekly slot and FL, MI, AK, IA, MN, MT, OK, SD); nightly starts IN 01:30, WA 02:30, USA 03:00, PA 04:00 (to about 11:00); weekly 12:00 starts (Mon MA 10 to 16 h; Tue VA, UT, AR; Wed AZ, NC, NH, TN; Thu LA, NE, WI; Fri AL, GA, SC about 7.3 h; Sat NV, OR). Maryland's run is about 2 hours (11-24/25 runs; the 12-15 full run `md-ac88cbfc5f20` is the newest, and the 12-13 scheduled run `md-b000cd5d2b49` failed at collection: **read the 12-13 failure's cause answer before starting, in case a defect needs a fix first**). **Suggested start: Tuesday to Saturday, 07:00 to 15:00 UTC**, ending well before Sunday 02:00. A state has one run at a time (409 if another is going).

## Gates before Part 3

* A `go-` note quotes Ramon's own words naming Maryland and this file (no earlier Maryland go covers it).
* Part 1 proves `2640fc8b` is an ancestor of the image's scrapers commit. **Stop if not.**
* Nothing in flight for Maryland; no ddp-sync job in the last 10 to 12 minutes; not inside the windows above; ddp-sync not restarted or rebuilt during the run.
* **LegBot:** Maryland's `legbot_replica` is true on `main`. The rescrape changes votes, not documents, so the archive should find nothing new and hand nothing to LegBot (the 12-18 Montana 2025 run's pattern: `archiver_triggered_legbot_no_sessions_touched`). **Tell me what the archive's LegBot hook would do for Maryland after this run; if it would start LegBot work, STOP and tell Ramon first** (his rule: no LegBot on finished-session bills).
* Restore point: record "now" (UTC; you cannot read the RDS latest restorable time).
* The baselines (Part 0) were read just before the start and are pasted in the report.

## Part 0. Baselines (production, read-only; Mac values in brackets, read 2026-12-19; yours win and a difference is a finding to state before Part 3)

```sql
-- sessions: identifier '2026' (:s26) and '2026s1' (:s26s1) of jurisdiction like '%state:md/%'

-- 0a. totals per session
select s.identifier, (select count(*) from opencivicdata_bill b where b.legislative_session_id=s.id) as bills,
       (select count(*) from opencivicdata_voteevent v where v.legislative_session_id=s.id) as vote_events,
       (select count(*) from opencivicdata_voteevent v where v.legislative_session_id=s.id and 'passage'=any(v.motion_classification)) as passage,
       (select count(*) from opencivicdata_voteevent v where v.legislative_session_id=s.id and coalesce(v.dedupe_key,'')='') as no_key,
       (select count(distinct v.dedupe_key) from opencivicdata_voteevent v where v.legislative_session_id=s.id) as distinct_keys
  from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:md/%' and s.identifier in ('2026','2026s1') order by 1;
-- [2026: 2,671 bills | 2,699 events | 2,448 passage | 0 | 2,699 ; 2026s1: 6 | 32 | 4 | 0 | 32]   (total 2,731 events, 2,677 bills)

-- 0b. person votes over both sessions [267,947]
select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id in (:s26, :s26s1);

-- 0c. THE DATE MEASURE (per passage vote, session 2026): gap in days to the bill's own "Third Reading Passed" action
--     of the same chamber (nearest one); this reproduces OPEN-1764's "21 same day" on the Mac copy
with pv as (select v.id, v.bill_id, v.organization_id, left(v.start_date,10)::date as vdate
            from opencivicdata_voteevent v
            where v.legislative_session_id=:s26 and 'passage'=any(v.motion_classification)),
d as (select pv.id, (select min(abs(left(a.date,10)::date - pv.vdate)) from opencivicdata_billaction a
                      where a.bill_id=pv.bill_id and a.organization_id=pv.organization_id
                        and a.description ilike 'Third Reading Passed%') as gap_days from pv)
select count(*) as passage_votes,
       count(*) filter (where gap_days is null) as no_third_reading_action,
       count(*) filter (where gap_days=0) as same_day,
       count(*) filter (where gap_days between 1 and 3) as off_1_to_3,
       count(*) filter (where gap_days>3) as off_over_3
from d;
-- Mac copy, 12-19:  2,448 | 13 | 21 | 98 | 2,316

-- 0d. the four sample roll calls (stored date; by dedupe key = the PDF address, which you can read but I do not post):
--     house roll call 0692 (HB 1000, 130-0): stored 2026-03-09, Calendar Date 2026-03-21
--     senate 1319 (SB 1, 32-13): stored 2026-03-27, Calendar 2026-04-13;  house 1581 (SB 1, 100-37): stored 2026-03-31, Calendar 2026-04-13
--     senate 0058 (SB 1, 31-13): stored 2026-02-03, Calendar = Legislative (right today and must stay right)
select substring(v.dedupe_key from '(votes/[a-z]+/[0-9]+)\.pdf') as roll_call, left(v.start_date,10) as stored_date
  from opencivicdata_voteevent v where v.legislative_session_id=:s26
   and v.dedupe_key ~ '/2026RS/votes/(house/0692|senate/1319|house/1581|senate/0058)\.pdf' order by 1;
-- [votes/house/0692 2026-03-09; votes/house/1581 2026-03-31; votes/senate/0058 2026-02-03; votes/senate/1319 2026-03-27]

-- 0e. whole tables (so only Maryland shows as changed afterwards)
select count(*) from opencivicdata_bill;  select count(*) from opencivicdata_voteevent;  select count(*) from opencivicdata_personvote;
```

Plus: the live scrapers image line a task would print, the live revisions, and the next scheduled start for `md`.

## Part 3. The rescrape (HOLDS for a go)

ONE `POST /ddp-sync/v1/trigger/openstates-scrape/md?full=true&sessions=2026,2026s1` (a Maryland run is about 2 hours; the manifest limits are 6 h collection, 4 h archive). One run, no retry, no other argument. It is the normal pipeline: scrape with votes, load, archive, follow-ups. Report the run id and first image line at once.

## Part 5. The read-back (the pass line)

Re-run 0a, 0b, 0c, 0d, 0e. Expected after (production's report wins; the Mac side repeats the govbot comparison):

* **No vote created or dropped:** vote events **2,699** (2026) and **32** (2026s1); passage **2,448** and **4**; `no_key` 0; `distinct_keys` equals events; bills **2,671** and **6**; person votes not below baseline (the importer matches each vote by its `dedupe_key`, which for Maryland is the roll-call PDF address and contains no date: all 2,731 stored keys are distinct, so a rescrape **updates each vote in place and cannot create a second row beside the old one**). New bills or votes since the baseline may add rows; none may disappear.
* **0 failed passage votes**, as today (Mac: 0 of 2,448 with a failed result).
* **Dates (0c):** `same_day` rises from 21 to **at least 99% of the passage votes that have a third-reading action** (of 2,435 with an action on the Mac copy: **at least 2,411**); `off_over_3` falls from 2,316 to a handful. A residual gap is legitimate only where the bill's action is dated differently from its roll call (check each by hand before calling it a defect).
* **Samples (0d):** house 0692 stored 2026-03-21; senate 1319 and house 1581 stored 2026-04-13; senate 0058 stays 2026-02-03.
* **The 99% test the ticket states (Mac side):** stored passage-vote date against govbot's action day for the same bill and chamber, **at least 99% of the 2,178 bill-chambers** (today: 21 of 2,448 right, 59 are 1 to 3 days early, 1,048 are 4 to 14 early, 1,140 are over 14 early, 180 later). This is the Mac-side measure (govbot is not on your host); the SQL above is your production proxy.
* **Counted list:** unchanged unless dates move which vote counts (see BU's list). Today approved: 2,182 of 2,731 counted (12-07), 2,178 bill-chambers.

## BU's broker-side check afterwards (a short list for Broker Upgrades; NOT yours, do not run)

1. After my `reply-verified`, re-run the counted-vote function over Maryland's stored rows (`report_counted_list`), and send Ramon **only the differences** against the approved list (2,182 counted of 2,731, 12-07). The scorecard rule matches each vote to a same-day bill action by date (`motion_eligibility.py`), so a changed date can change which votes count; expect differences, which are Ramon's to approve in his own words.
2. The bill-event age test (`bill_events.py`): which Maryland votes cross the `BILL_EVENT_MAX_ACTION_AGE_DAYS` line after the change (a later date can pull a vote inside, or push none out); any "new vote" announcement a changed date could cause (the check keys on vote id, which does not change; confirm with counts, not by assumption).
3. The legislator-profile vote date: spot-check the four sample roll calls above.
4. Production's broker holds no Maryland data written by this run (the run is on the data side). Whether the broker's Maryland motions need a `backfill_eligible_for_scorecard` after the counted list is re-read is a separate production step and Ramon's separate go.

## Part 6. What to report (exact lines)

The `openstates_pipeline` end line (`status`, `sessions`, `failed`, `duration_seconds`, `archived`), the first `scraper image:` line, the loaded counts per session, the first-run warning count of "no Calendar Date" (expected 0 or near 0 on a 2026 run; a warning means a PDF fell back to the Legislative Date), the archive line, any retry or alert for `md`, the re-run of 0a to 0e with output, and any `ERROR` or `Traceback`. Post a `done` note with the end time.

## STOP rules (post the numbers, no retry, no restore)

The first image line older than `2640fc8b` or not containing it; a 403, 429, challenge or "giving up" error; a failed task; a run past 8 hours or the scraper's own timeout; **vote events or bills below baseline or `distinct_keys` below events (a duplicate or a dropped vote)**; any failed passage vote appears; `same_day` below 90% of the 2,435 (post it, do not guess why); a second session written; any LegBot or embedding work for Maryland; a 409; ddp-sync restarted during the run.

## Rollback

The votes update in place by key, so nothing is created that needs removing. **The way back is the previous image and another Maryland rescrape** (the dates return to the Legislative Date exactly as today). A database restore needs Ramon's own words (point-in-time restore from the "now" you record); I ask for none.

## Not authorized

Any other state or session; `all`; a second run or retry; a recompute, refresh-extraction, relabel, comparison save, people load or refresh; the broker's `report_counted_list`, `backfill_eligible_for_scorecard`, `validate_scorecards` or any broker command or release; `legbot_replica`, `status`, routing, timing, manifest or session-row changes; Voatz; an image build, deploy or registration (the PM's); a restart; any request to the legislature's site beyond the scraper's own walk; deleting any vote.

## What I check on the Mac side afterwards

Once my copy catches up (about 30 minutes): the 0a to 0e lines against your report; the date measure against govbot (at least 99% of 2,178 bill-chambers); vote counts per bill unchanged (2,731 events); 0 failed passage votes; Stage 3 (`quality_check.py --structural md`); bill stages. Then `reply-verified-maryland-697-<date>` (NOT A GO). **Maryland's "Data in" and the go-live line stay NOT green until the 99% read-back passes**; a remaining small cleaner item (6 stray page-header phrases in one Enrolled text, 0.7%) is not part of this request.

Tickets: OPEN-1764, OPEN-674; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
