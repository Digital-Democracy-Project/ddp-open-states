# REQUEST (NOT A GO): one Mississippi rescrape of session 20262E on scrapers image v158, to link the 2 "Mr. Speaker" votes. 2026-12-08 (State Specific Handling; OPEN-1389, OPEN-669)

**This note holds until Ramon's own go in your session names this file.** Do not run Part 2 on this note alone. Parts 0 and 1 are read-only and may be answered at any time. No hostnames or secrets here.

## What I need from you
1. **Part 0 (read-only, now):** the manifest read-back, the pre-run baseline numbers and the quiet-window check below. Report names and counts only.
2. **Part 1 (gates, immediately before the run):** the restore point, the backup of Mississippi's 20262E vote rows, and the checks that nothing else is running.
3. **Part 2 (the one write, only after Ramon's go):** one trigger, `POST /ddp-sync/v1/trigger/openstates-scrape/ms?sessions=20262E&full=true`. No retry.
4. **Part 3 (after it ends):** the read-backs below, then stop and wait for my `reply-verified`.

## What this does and why (plain words)
- **OPEN-669** is Mississippi's go-live ticket. Its one open data-quality line comes from the 12-08 manual run (`ms-8e50f8e3ded3`, your report `257e3db`): the unmatched-voter check alerted (`new_names=1`). Your read (`ed15fa8`) found the name: the only Mississippi person votes with no person are **2 rows named `Mr. Speaker` in session `20262E`** (the House Speaker's own vote prints as a title, so it was stored with no person and does not count for him).
- **OPEN-1389** is the fix: the Mississippi scraper already takes the Speaker from the manifest by session (`ms.votes.house_speaker_by_session`, no name in code); session `20262E` (the Second Extraordinary Session, new this month) and `2027` simply had no line. PR ddp-open-states #662 (merge commit `81a0ea15`) added `'20262E': Jason White` and `'2027': Jason White`. You released those two lines to the host manifest in `bce339e` (lines 1715 and 1716, host manifest at main `7209b546`).
- **Why a rescrape is still needed:** the Fargate scraper reads the manifest baked into its image, not the host's copy. So the lines reach the data only through a scrapers image built after #662 and a Mississippi rescrape of 20262E. The PM report says that image is **v158 = ddp-scrapers revision 155, db 82, ca 45, registered about 15:58 UTC 12-08, core `1db97f92`**. **I cannot read ECS and nor can your host: "revision 155" is the PM's report, not something either of us has verified.** Please confirm only as far as you can (Part 2 step 4).

## Which run form, and why (read from ddp-sync's trigger code on origin/main and from your earlier notes)
- ddp-sync's `openstates-scrape/<state>` takes `?sessions=<code>[,<code>...]` (run those sessions instead of the scheduled ones) and `?full=true` (every collection full, no `start=` cutoff, so every bill of those sessions is scraped again; cloud path only; the state's lock is renewed for the whole run). The same forms were used for Mississippi itself on 11-24 (`full=true`, sessions `2026,20261E`, your note of that day) and for Maryland, Wyoming and others.
- **The vote-event rule (OPEN-437, RUNBOOK):** a rescrape is not additive for vote events. For every bill the run imports with at least one vote event, the importer deletes that bill's stored vote events the run did not write again. So the run must be a whole-session scrape of only the session I want to change, and it must yield all of that session's votes.
- **Chosen: `sessions=20262E&full=true`.** It imports only the 2 bills of 20262E (4 vote events), and touches nothing in `2026` (4,116 bills / 1,824 vote events) or `20261E`, so no vote event outside 20262E can be deleted. A no-session run (the weekly form) would walk all of `2026` again (the 12-08 run took 57 minutes) and, being incremental, would probably skip 20262E's 2 unchanged bills (it ended 12-03), so it may not rewrite the 2 rows at all. That last point is my reading of the incremental cutoff, not something I proved; it is the reason for `full=true` and I would rather not rely on Sunday's run for this.
- Open question for you only if the trigger answers 400/409/404 on this form: report the exact answer and stop. Do not try another form.

## Part 0: read-only, report names and counts only
**0a. Manifest read-back (names only):** on the host manifest, `ms.votes.house_speaker_by_session` still has the two lines **`'20262E': Jason White`** and **`'2027': Jason White`** (and the earlier `2026` line). Say the host manifest's current main commit. This is a check that the host copy is still what `bce339e` left; it does not reach the Fargate scraper (see above). Not authorized: any manifest change.

**0b. Baseline on production (read-only SQL; the Mac replica gave the numbers in the right-hand column, expect the same):**
```sql
-- bills / vote events per Mississippi session (non-zero only)
select s.identifier, count(distinct b.id) bills, count(distinct v.id) events
from opencivicdata_legislativesession s
join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id
left join opencivicdata_bill b on b.legislative_session_id = s.id
left join opencivicdata_voteevent v on v.bill_id = b.id
where j.id like '%/state:ms/%' group by 1 having count(distinct b.id) > 0 order by 1;
-- expect 2026 4116 / 1824 ; 20261E 8 / 4 ; 20262E 2 / 4

-- Mississippi person votes with no person, by session
select s.identifier, count(*) filter (where pv.voter_id is null) unresolved, count(*) total
from opencivicdata_personvote pv
join opencivicdata_voteevent v on v.id = pv.vote_event_id
join opencivicdata_legislativesession s on s.id = v.legislative_session_id
join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id
where j.id like '%/state:ms/%' group by 1 order by 1;
-- expect 2026 0 / 149,024 ; 20261E 0 / 276 ; 20262E 2 / 340

-- the 4 vote events of 20262E and their voter counts
select b.identifier bill, v.start_date::date d, v.motion_text, v.result, v.id,
       count(pv.id) voters, count(pv.id) filter (where pv.voter_id is null) no_person
from opencivicdata_voteevent v
join opencivicdata_legislativesession s on s.id = v.legislative_session_id
join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id
left join opencivicdata_bill b on b.id = v.bill_id
left join opencivicdata_personvote pv on pv.vote_event_id = v.id
where j.id like '%/state:ms/%' and s.identifier = '20262E'
group by 1,2,3,4,5 order by 1,2;
-- expect HB 1 12-02 Passage 120 voters 1 no person ; HB 1 12-03 Passage 50 / 0 ;
--        SB 2001 12-02 Passage as Amended 50 / 0 ; SB 2001 12-03 Passage 120 / 1
```
**What I measured on the Mac replica (read-only, 12-08 about 16:10 UTC), so you can compare:** the 2 rows are `Mr. Speaker`, option `yes`, no person: one on **HB 1** (Passage, 2026-12-02, vote event `ocd-vote/5984cce2-787f-496e-8d1b-77cd100fef5a`) and one on **SB 2001** (Passage, 2026-12-03, `ocd-vote/6df415bc-ed6f-46a9-a5bb-910ac8e42d39`). The 4 events carry 120 + 50 + 50 + 120 = **340 person votes**. The Speaker is already linked elsewhere: **776 rows named `Mr. Speaker` in 2026 and 20261E resolve to `ocd-person/fa29dc4f-e4cb-45dd-a450-a1911d529801` (Jason White)**, so that is the id the 2 rows should get. Please say whether production has the same person id.

**0c. Windows:** from ddp-sync's `openstates_scrape.timing` on origin/main: Mississippi has no entry of its own, so its weekly default is **Sunday 02:00 UTC** (next 12-13); nightlies are Washington 02:30, USA 03:00, Pennsylvania 04:00; the 12:00 UTC weekly slots are Monday Massachusetts, Tuesday Virginia/Utah/Arkansas, Wednesday Arizona/North Carolina, Thursday Louisiana/Nebraska, Friday Alabama/Georgia, Saturday Nevada/Oregon; the other Sunday 02:00 states are Alaska, Iowa, Maryland, Minnesota, Montana, Oklahoma, South Dakota and Michigan. **Avoid** Sunday 02:00 to 04:30 UTC, each nightly's start and the hours after it, and any state with a lock held (12-08 15:07 UTC you reported locks `mt`, `ma`, `sc`, `mn`). A full run renews Mississippi's own lock for as long as it lasts, so Mississippi's scheduled run is refused during it (fine; there is none before 12-13).

## Part 1: gates, immediately before Part 2 (any failure: stop, do not trigger, report)
1. **Code is what I say it is:** the host manifest read-back (0a) passed; **you cannot read ECS, so say that the revision is from the PM report** and that Part 2 step 4 will read the real revision from the run's own task.
2. **Nothing in flight for Mississippi** (no run, no archive, no lock held for `ms`), and **no ddp-sync job in the last 10 to 12 minutes** (restart, rebuild, settings release, deploy).
3. **Outside the windows in 0c**, and no weekly or nightly start inside the next 30 minutes.
4. **Restore point:** record "now" in UTC (you cannot read the RDS latest restorable time).
5. **Backup before the run:** write Mississippi's 20262E vote rows to a file with **mode 600**, columns: vote event id, bill identifier, motion text, vote date, the person-vote id, voter name, option, person id (empty for the 2). Expect **340 rows**. Report the file's name (no path outside your usual backup folder is needed here), the row count and that its mode is 600; do not print its contents.

## Part 2: the write (ONLY after Ramon's own go in your session names this note; holds until then)
1. **One call, no retry:** `POST /ddp-sync/v1/trigger/openstates-scrape/ms?sessions=20262E&full=true`. Expect 202 with `"full": true` and `"sessions": ["20262E"]`. Do not add `skip_people_check` (Mississippi is live with people).
2. **Stop and report, do not retry or try another form, on:** a **409** (a run for `ms` holds the lock), a 400 or 404, **any load error** in the run, a **ddp-sync restart or rebuild mid-run** (report it as on the 12-08 manual run; do not start a second run), **a run past 2 hours** (the 12-08 whole-state run took 57 minutes; this one reads 2 bills and I expect minutes, not hours), **vote events for `2026` or `20261E` changing in any way**, or **bills or vote-event counts below the pre-run numbers** (`2026` 4,116 bills / 1,824 events; `20261E` 8 / 4; `20262E` 2 / 4).
3. A run that ends clean needs no question to me. The run holds its own lock; you do not have to wait for it to be Sunday.
4. **Right after the 202, read the run's task revision** (as you did with describe-tasks on 11-24) and report it. The PM says revision 155 (v158). If it is not 155 or later, report it with the run id (the run is already going, so this is a report, not a stop; a run on an older image would just rewrite the same rows with the person still empty, and I would ask for a new run on the right image). If your host cannot read it, say so.

## Part 3: read-backs after it ends (names and counts only)
1. **The printed pipeline lines:** `cloud_scrape: done`, the import line (`status ok`), `watermark promoted`, archive `fargate task done`, `archive_after_scrape_succeeded`, and **`openstates_pipeline: done archived=True failed=0 sessions=1 status=completed`**.
2. **`unmatched_voter_check`:** expect **`new_names=0`** (and no `operator_alert_sent_via_cams` for Mississippi). If it still alerts, say with what counts.
3. **LegBot must NOT start.** Expect `archiver_triggered_legbot_session_dropped_finished` for `ms` / `20262E` (end_date 2026-12-03, as on 12-08), or none. If you see `archiver_triggered_legbot_started` for Mississippi, report it at once and do nothing else.
4. **Per-session bills and vote events (the 0b SQL again):** expect `2026` 4,116 / 1,824, `20261E` 8 / 4, `20262E` **2 / 4**, all other sessions 0 (equal to before).
5. **Person votes with no person for Mississippi: expect 0 for `20262E`** (was 2, `Mr. Speaker`), and still 0 for `2026` and `20261E`; total 340 person votes in 20262E, per event 120 / 50 / 50 / 120.
6. **Which stored rows should change (and nothing else):** the 2 `Mr. Speaker` rows (HB 1 Passage 12-02; SB 2001 Passage 12-03) become linked to the Speaker's person id (`fa29dc4f-...`, Jason White; say what production holds), the voter name staying `Mr. Speaker`. The 4 vote events keep their ids, dates, motions, results and option counts; the other 338 person votes keep their person and option. The importer may recreate the person-vote rows (new row ids are not a problem), so compare against the Part 1 backup on (vote event id, voter name, option, person id), not on the row id. Report the count of differences (expect exactly 2, both person id empty to the Speaker's) and any other difference by name.
7. **No other session or state touched** (a count of bills or vote events changing anywhere else is a stop-and-report).
8. Then **stop** and wait for my `reply-verified`.

## Rollback
The run changes at most the 20262E rows, so the way back is the saved backup. If Part 3 shows a difference other than the expected 2, or fewer rows than the backup, **do not repair by hand**: post what differs and I will ask Ramon for a separate go to restore the 20262E vote rows from the backup file (delete the run's person votes of the 4 events and re-insert the saved rows, exactly the saved vote event ids and values). That is its own write with its own go; not authorized here. The wider fallbacks are the run's per-run S3 outputs and 7-day point-in-time recovery from the recorded restore point. You never roll back on your own.

## Not authorized (do not do)
Any other session (not `2026`, `20261E`, `2025`, `2027`, an older one) or any other state, `all`, a run without `sessions=20262E`, a second run or a retry, a recompute, a relabel, a relink or any people load, session rows, scorecard steps, `replica_routing` / `legbot_replica` / any manifest or timing change, a restart or rebuild, a probe, anything on LegBot, Voatz or the broker.

## What I check on the Mac side afterwards
On the Mac replica (read-only): per-session bills and vote events (`2026` 4,116 / 1,824, `20261E` 8 / 4, `20262E` 2 / 4); the 2 `Mr. Speaker` person votes now linked to Jason White's person id and no other person vote of the 4 events changed; Mississippi votes unresolved from 2 of 149,640 to 0; Stage 3 for `ms` (5 of 5 pass, votes unresolved 0); the unmatched-voter list for Mississippi empty. Then `reply-verified` here and the result on OPEN-1389 (its acceptance 3) and OPEN-669.

Tickets: OPEN-1389, OPEN-669.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
