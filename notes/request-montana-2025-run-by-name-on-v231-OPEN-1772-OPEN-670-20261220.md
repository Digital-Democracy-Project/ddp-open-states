# REQUEST (NOT A GO): Montana, ONE run of the 2025 session by name on scraper image v231, so the new "lost second reading counts as that chamber's vote" labels (#701) are stored (OPEN-1772, OPEN-670)

Drafted 2026-12-21 about 01:05 UTC (host clock of the Mac). Nothing here is a go. Part 0 is read-only and may be answered any time. Part 2 (the run) HOLDS UNTIL A GO NOTE that quotes Ramon's own words naming Montana session 2025 and this file. This is the ONE production step of the Montana sequence that needs Ramon's own go; the three companion notes (baselines and backfill dry run; validate and reconcile; counted list after the run and approval of the new number) are read-only.

## What I need from you (numbered)

1. **Part 0 (read-only, now):** the live scraper image line a task would print, the baselines in Part 0 on production, and "nothing in flight for Montana".
2. **Part 2, ONLY after a go note quoting Ramon's own words:** ONE call `POST /ddp-sync/v1/trigger/openstates-scrape/mt?sessions=2025`, no `full`, no `skip_people_check`, no other argument, no retry. Report the run id and the first `scraper image:` line at once.
3. **After the run:** post the lines in Part 5 and the read-back in Part 4, then stop. I post `reply-verified-montana-2025-<date>` (NOT A GO). Do not run anything else of the Montana sequence on your own.

## Read this first: this is a DIFFERENT run from the twin-vote one ("Montana needs no run" does not cover it)

Your 12-20 notes (`4c8eb4b4`, `a0a34cd6`) say "Montana needs no run". That answer was to MY earlier question (`9e725d7e`): whether the twin-vote fix (#674) and the repeated-identifier fix (#675) needed a 2025 run. They did not: your 12-18 run `mt-c6cbdcdf101f` already carried both (scrapers `48589a64`, `ddp-scrapers:219`). That answer is right and stays right.

**This run is about something else.** Scrapers **#701** (OPEN-1772, merged `d09f46fa`; the change itself `6bbb146e`) is new in image v231 and was NOT in the 12-18 run. Ramon's own words (his /ask-me, relayed on OPEN-1772, 2026-12-20): "Yes, count them as that chamber's vote". The rule only reaches stored rows through a Montana re-read of the 2025 session by name (the session ended 2025-04-30, so the weekly Montana run, which reads 2027 only, never re-reads it). Without this run the replica and the data service keep the old labels and the counted number stays 1,849. **So Montana DOES need a 2025 run by name on v231.** Please do not read "Montana needs no run" as covering it.

## What this does and why (plain words)

Today a Montana bill that dies in a chamber on a lost second-reading vote has no "passage" label on that vote, so the chamber's vote on it is not counted for scorecards. Ramon decided it should count as that chamber's passage vote. #701 gives the "passage" label to a chamber's last LOST second-reading whole-chamber roll call on a House or Senate bill, and only when that chamber has no passage roll call on the bill yet and no later second-reading roll call of its own passed. Results are not changed, only the label. Resolutions stay out (OPEN-1618: bills only). The run re-reads the whole 2025 session and updates the stored vote events whose label changed.

## The exact code (cite from the PM's v231 report, ops-handoff `d9f7c923`)

* Scraper image **v231**: `ddp-scrapers:v231` sha256:bd5c8727637331f6d3f1eccbb05630bbdfc06b0998f183799f7ed34a06399e41.
* Task definitions: **`ddp-scrapers:228`**, **`ddp-scrapers-db:155`** (and `ddp-scrapers-ca:118`, not used here). The previous v230 is 227 / 154 / 117. ECS resolves the LATEST ACTIVE revision, so the next launched task uses v231. Tasks already running keep their old image; a task started mid-run by one of them may pick v231 (mixed images happened on the 12-18 run and were harmless).
* Core `92b0695eb27af84d8202583bd38161572a48c7b2`; scrapers fork main `89d64c2be2afb5221e1873611bcdbc39ba3fd02f`.
* The change: scrapers `6bbb146eb` (OPEN-1772), merged as `d09f46fac` (#701); both are ancestors of `89d64c2b` (checked on the Mac, 2026-12-21). `dbd2c576` (#674) and `62c7d872` (#675) are ancestors too.
* **Prove it (Part 1a):** the first `scraper image:` line of the Montana collector task shows a scrapers commit that has `6bbb146eb` as an ancestor (it should read `89d64c2b...` or later). **Older than that: STOP** (the run would store nothing new).

## Windows to avoid (UTC; ddp-sync `config/sync_schedule.yaml` `openstates_scrape.timing` on `main`, read 2026-12-21)

* 05:00 to 07:00 daily (host busy). **Sunday from 02:00** (Montana's own weekly 2027 run is `mt: weekly, sunday, 02:00`; FL, MI, AK, IA, MD, MN, OK, SD start then too).
* Nightly starts: IN 01:30 (about 50 min), WA 02:30, USA 03:00, PA 04:00 (to about 11:00).
* Weekly 12:00 starts: Mon MA (10 to 16 h); Tue VA, UT, AR; Wed AZ, NC, NH, TN; Thu LA, NE, WI; Fri AL, GA, SC (about 7.3 h); Sat NV, OR.
* The 2025 run took about 4 h 25 min (12-18, with its archive to about 20:24 UTC) and 4 h 21 min collection (12-13). **Suggested start: Tuesday to Friday, 07:00 to 14:00 UTC**, nothing else of Montana running. A state has one run at a time: a trigger while Montana runs answers 409 (then stop).

## Gates before Part 2

* A `go-` note quotes Ramon's own words naming Montana session 2025 and this file.
* The image line shows the code in Part 1a. No `ddp-scrapers` task is running for Montana; **no ddp-sync job started in the last 10 to 12 minutes**; not inside the windows above; ddp-sync is not restarted during the run (a restart would be a separate ask).
* **Restore point:** record "now" (UTC). The run adds and updates rows by their keys and deletes nothing (`sweep_import: false`); a restore would be a point-in-time restore on Ramon's own words only. I ask for none.
* **LegBot and embedding must not run on 2025 bills** (Ramon's 12-04 rule). Confirm the two guards (SYNC-243, SYNC-267) are in the ddp-sync build you run; the 12-18 run showed `archiver_triggered_legbot_no_sessions_touched` and `knowledge_base_embedding_run bills=0`. If you cannot say 2025 bills will not reach LegBot: **STOP and tell Ramon.**
* Voatz off; no emails.

## Part 0. Baselines (production, read-only; Mac-copy values in brackets, read 2026-12-21 01:00 UTC; the Mac copy lags production by up to about 30 minutes; yours win, a difference is a finding)

`:s25` and `:s27` = `select s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id where j.id like '%state:mt/%' and s.identifier='2025'` (and `'2027'`). No ids are posted: counts only.

```sql
-- 0a. session 2025 totals
select (select count(*) from opencivicdata_bill where legislative_session_id=:s25) as bills,                 -- [4,495]
       (select count(*) from opencivicdata_voteevent where legislative_session_id=:s25) as vote_events,       -- [9,235]
       (select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
         where v.legislative_session_id=:s25) as person_votes;                                               -- [472,791]
-- 0b. labels: passage-labelled and empty-labelled vote events in 2025
select count(*) filter (where 'passage'=any(motion_classification)) as passage_events,                        -- [2,116]
       count(*) filter (where motion_classification='{}') as empty_events                                     -- [3,893]
from opencivicdata_voteevent where legislative_session_id=:s25;
-- 0c. same-voter-twice pairs in 2025 (stop rule count) -- [0]
select count(*) from (select p.vote_event_id, p.voter_id from opencivicdata_personvote p
  join opencivicdata_voteevent v on v.id=p.vote_event_id
  where v.legislative_session_id=:s25 and p.voter_id is not null group by 1,2 having count(*)>1) x;
-- 0d. 2027 must not move: bills [4,916 on the Mac, prod read 4,904 on 12-18 and moves with the weekly run], vote events [0]
select count(*) from opencivicdata_bill where legislative_session_id=:s27;
select count(*) from opencivicdata_voteevent where legislative_session_id=:s27;
-- 0e. counted passage-labelled bill-chambers (last passage-labelled event per bill and chamber): [1,849 on 1,012 bills; last one failed 33]
with p as (select v.bill_id, v.organization_id, v.result, row_number() over (partition by v.bill_id, v.organization_id
             order by v.start_date desc, v.id desc) rn
           from opencivicdata_voteevent v where v.legislative_session_id=:s25 and 'passage'=any(v.motion_classification))
select count(*) filter (where rn=1) as bill_chambers, count(distinct bill_id) as bills,
       count(*) filter (where rn=1 and result<>'pass') as last_failed from p;
```

(0e is my SQL replay of the broker's rule on stored labels; it gives 1,849 on 1,012 exactly as Ramon's accepted number. The broker's own `report_counted_list` also counts "failed" by the vote's own result and ties, and reads 38; the companion note `request-montana-counted-list-after-run...` uses the broker's own number. Use that for the approval; use 0e only as the "previous + 130" check.)

**The twin read-back (same text before and after; counts only):** the fixed query of my note `9e725d7e` ("The fixed twin read-back"; Mac copy now **23 groups | 24 extra rows | 7 within 10 min | 7 | 16 over 10 min | 17**, the same as 12-19). I expect it to be unchanged: #701 changes labels only.

**The candidate count (what #701 will label), Mac copy 2026-12-21 (an approximation from stored columns: the stored rows do not keep the bill-action text, so "second reading" is stood for by the motion text; the scraper uses the action text):**

```sql
with ev as (select v.id, v.bill_id, b.identifier as ident, v.organization_id as org, o.classification as chamber,
                   v.start_date, v.result, v.motion_text, v.motion_classification as cls
            from opencivicdata_voteevent v join opencivicdata_bill b on b.id=v.bill_id
            join opencivicdata_organization o on o.id=v.organization_id
            where v.legislative_session_id=:s25),
lost as (select e.*, row_number() over (partition by bill_id, org order by start_date desc, id desc) rn from ev e
         where result='fail' and cls='{}' and ident ~ '^(HB|SB) '
           and motion_text ~* '^do (pass|concur|adopt)( as amended)?$')
select count(*) as candidates, count(*) filter (where chamber='lower') as house,
       count(*) filter (where chamber='upper') as senate, count(distinct bill_id) as bills
from lost l where rn=1 and not exists (select 1 from ev x where x.bill_id=l.bill_id and x.org=l.org
  and ('passage'=any(x.cls) or (x.result='pass' and x.start_date>=l.start_date
       and x.motion_text ~* '^do (pass|concur|adopt)( as amended)?$')));
-- Mac copy 2026-12-21: 130 | 78 | 52 | 130
```

## Part 2. The run (HOLDS for a go note)

ONE `POST /ddp-sync/v1/trigger/openstates-scrape/mt?sessions=2025` (the shape of the 12-13 and 12-18 runs; the 12-18 one was `mt-c6cbdcdf101f`, Ramon's words `6bbfef09`, your read-back `994ac56e`). No `full`, no `skip_people_check`, no retry. It does not touch the 2027 session. Report the run id and the first `scraper image:` line at once.

## Part 4. What I expect after (your report wins; a difference is a finding, post the numbers)

Re-run 0a to 0e, the twin read-back and the candidate query.

| Read | Before (Mac copy) | Expected after | Tolerance |
|---|---|---|---|
| 2025 bills | 4,495 | 4,495 | not below baseline |
| 2025 vote events | 9,235 | 9,235 (only the label changes) | not below baseline; a few new ones allowed (5) |
| 2025 person votes | 472,791 | 472,791 | not below baseline |
| passage-labelled events (0b) | 2,116 | **2,246 (= previous + 130)** | exactly +130, tolerance 125 to 135 |
| empty-labelled events | 3,893 | 3,763 (= previous - 130) | 3,758 to 3,768 |
| counted bill-chambers (0e) | 1,849 on 1,012 | **1,979 on 1,096** (House +78, Senate +52; 0 resolutions) | 1,975 to 1,985; bills 1,093 to 1,100 |
| same-voter-twice pairs (0c) | 0 | 0 | stop above 11 |
| twin read-back | 23 / 24 / 7 / 7 / 16 / 17 | unchanged | any change: report, do not act |
| 2027 bills / vote events | 4,916 / 0 on the Mac | unchanged by this run | vote events 0 |

Loader line: I expect about **130 vote events updated, 0 new** (`vote_event: 0 new ~130 updated ~9,100 noop`; tolerance: updated 125 to 150, new 0 to 5). The 130 are the changed labels; the vote counts and member votes on them do not change (about 10,355 member yes/no votes from 151 legislators sit on those 130 events in the stored copy; the research figure was about 10,902).

**The four skip rules (the scraper must NOT label these; check a sample if the 130 is off):** (1) the chamber already has a passage roll call on that bill (a third reading); (2) a later second-reading roll call of the same chamber passed (the loss was reversed); (3) resolutions (HJ, SJ, HR, SR and the like) are never labelled; (4) amendments, postponements, reconsiderations and take-from-committee motions are not whole-chamber second-reading roll calls.

**If the numbers differ:** passage-labelled plus 0 (nothing changed): the task ran an older image or the bills were not re-read: post the image lines, do not retry. Plus more than 135: stop and post the per-chamber split and 10 bill identifiers (no names). Vote events or person votes BELOW baseline: stop, post, no restore without Ramon. Anything on 2027 or on a session other than 2025: stop.

## Part 5. What to report (exact lines)

The `openstates_pipeline` end line (`status`, `sessions`, `failed`, `duration_seconds`, `archived`); the first `scraper image:` line of the collector and the loader's image revision; the loader line; `cloud_scrape: done`; the archive line and follow-ups (`archiver_triggered_legbot_no_sessions_touched`, `knowledge_base_embedding_run bills=0`); any alert or retry; the re-run baselines with output; any `ERROR` or `Traceback`. Post a `done` note with the end time.

## STOP rules (post the numbers, no retry, no restore)

A collector image older than the code in Part 1a; a 401, 403, 429, challenge or "giving up" connection error; a failed task; a run past 8 hours; vote events, bills or person votes below baseline; same-voter-twice pairs above 11; any change in 2027 or any session other than 2025 written; **any LegBot or embedding work on 2025 bills**; a 409; ddp-sync restarted during the run; the labelled count not previous + 130 within the tolerance.

## Rollback

The run updates rows by their keys and deletes nothing outside the bills it re-reads. There is no data rewrite to undo. To undo the labels, the way is a fix in the scraper (revert #701 in a later image) and one more run by name; I ask for neither. A restore needs Ramon's own words. Image rollback (`aws ecs deregister-task-definition` for 228, 155 and 118) is the PM's, needs Ramon's go, and is not part of this ask.

## Not authorized

Any other state or session (not 2027, not `full`, not "all"); a second run or a retry; a refresh, recompute, relabel or people load; a scrape of any other state; a restart of ddp-sync or anything else; a real `backfill_eligible_for_scorecard`, a scorecard rebuild, or any broker command (the companion notes are read-only and separate); an image build or deploy; manifest, routing, `legbot_replica`, status, timing or Voatz changes; deleting any stored vote; anything beyond the ask.

## What I check on the Mac side afterwards

The same numbers on the Mac copy once it has caught up (up to about 30 minutes), the 130 per-chamber split (House 78, Senate 52), the twin read-back, 2027 counts, Stage 3 `quality_check.py --structural mt`, and that no LegBot activity touched 2025 bills; then `reply-verified-montana-2025-<date>` (NOT A GO).

## NOT VERIFIED

* The live `scraper image:` line and whether ECS gives the collector `ddp-scrapers:228` (from the PM's report; to be read at the run).
* The production baselines (all Mac-copy figures above; the copy lags up to about 30 minutes; the 12-18 run is the latest Montana 2025 write on it, 19:31 UTC).
* That the 130 is exact in production: my SQL stands in for the scraper's rule without the bill-action text; the scraper's own count is what the run stores. A few off either way is a finding, not a failure; the tolerance above is the line.
* The 10,902 member-vote figure (I measured 10,355 yes/no on the 130 events, 151 legislators; the research figure may count other options).
* That the data service (api-v3) reads the new labels at once: the counted-list note covers this.

Tickets: OPEN-1772, OPEN-670; epic OPEN-536. Sequence: this run, then the three read-only notes (baselines and backfill dry run; validate and reconcile; counted list after the run and the new number).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
