# REQUEST (NOT A GO): Ohio, ONE rescrape of session 136 on the scrapers image that carries #692, then a read-back of the six "Objection of the Governor sustained" votes (OPEN-1754, OPEN-992)

Written 2026-12-19. Nothing in this note is a go. Part 0 and Part 1 are read-only and may be answered at any time. The image (Part 2 is the PM's, not yours) and the run (Part 3) HOLD until a `go-` note quotes Ramon's own words naming Ohio session 136 and this file.

## What I need from you (numbered)

1. **Part 0 (read-only, now):** the baselines below (exact SQL), the Ohio manifest values as the host reads them (`status`, `enrollment.legbot_replica`, `archive.enabled`), whether a scheduled Ohio run is expected on the host (see "Is there a scheduled run?"), and which ddp-sync jobs or runs are scheduled or going in the window you pick.
2. **Part 1 (read-only, when the PM posts the image tag in an `update-` note):** prove the launched image carries scrapers `89959fe6` (PR #692) as an ancestor and print the first `scraper image:` line and the live task-definition revisions. Write nothing.
3. **Part 3 (HOLDS for a go):** ONE `POST /ddp-sync/v1/trigger/openstates-scrape/oh?sessions=136`, no `full`, no `skip_people_check`, no retry, no other argument (the same shape as your 12-10 and 12-12 Ohio runs and as the 12-20 request, `request-ohio-session-136-one-scrape-sunday-20261220-legbot-off-NOT-A-GO-OPEN-992-20261214`).
4. **Part 4:** after the run and its archive, post the exact lines (Part 6) and the read-back counts (Part 5), then stop until I post `reply-verified-ohio-692-<date>` (NOT A GO).

## What this does and why (plain words)

Ohio's legislature stores six votes worded "Objection of the Governor sustained" (HB 96 four times: House 52-44, 48-47, 52-40 and Senate 19-13; SB 278 House 59-36, stored twice) as `result = pass` with the label `passage`. They are override votes that **lost** (the veto stands; an override needs three fifths: 60 of 99 in the House, 20 of 33 in the Senate). Counted as passage they would put wrong "passed" votes on legislators' records. Scrapers PR #692 (OPEN-1754, merged to the scrapers fork's `main` as `89959fe60e6c4633a0ee55ad758a9d2511a239d5`, 2026-12-19 22:22 UTC) makes those votes `result = fail` with **no** passage label. Stored votes change only through a new image and an Ohio rescrape. Ohio is not incremental (`scrape.start_filter: false`), so one run of session 136 re-reads every bill and its votes.

Ticket keys: OPEN-1754 (the fix), OPEN-992 (Ohio go-live), epic OPEN-536. Ohio's `legbot_replica` is false; nothing here touches LegBot, the broker, scorecards or the website.

## The exact code

* **Scrapers:** fork `main` at or after `89959fe60e6c4633a0ee55ad758a9d2511a239d5` (#692). Current fork `main` is `5384d4d99` (it also carries #697 Maryland and #698 Arkansas, so the same image serves the Maryland request, `request-NOT-A-GO-maryland-697-image-rescrape-readback-OPEN-1764-20261219`).
* **Image tag:** `<tag>` (placeholder). **The PM's session picks the tag and registers the task definitions** by running `deploy-scrapers-image.sh` (standing rule, HOUSE-RULES; ECS is denied to your host). The PM will post the tag, the core pin, and the revisions in an `update-` note naming this request. Do not start Part 3 until that note exists.
* **Today's newest image** (your note `e554c1e5`, 12-19 22:45 UTC) is v229: scrapers `3f266ce7`, which does NOT contain #692 (nor #697, #698). A run on v229 would leave the six votes as they are.
* The change is ETL only (`scrapers/config/motion_classification.yaml` oh block, `scrapers/classify_motion.py`, `scrapers/oh/bills.py`); no core, ddp-sync or manifest change.

## Is there a scheduled run? (answer in Part 0)

Ohio has no `openstates_scrape.timing` entry in ddp-sync's `sync_schedule.yaml` (`origin/main`). A `scraping` state with no entry is never started by the scheduler (SYNC-223), but a state at manifest `status: live` falls to `defaults` (Sunday 02:00 UTC weekly). The ddp-open-states `jurisdictions.yaml` on `main` has Ohio `status: live`. **Tell me what the host's manifest says and whether a Sunday 02:00 Ohio run is expected.** If the new image is live before a scheduled Ohio run and that run covers session 136, **that run is the rescrape** (do NOT also trigger one: a state has one run at a time, a second answers 409); report its lines instead. If you tell me the scheduled run will not cover 136 or does not exist, the manual trigger stands.

## Windows to avoid (UTC; read from ddp-sync `config/sync_schedule.yaml` on `main`)

* **05:00 to 07:00 every day**, and **Sunday from 02:00** (the weekly default: FL, MI, AK, IA, MD, MN, MT, OK, SD, and Ohio if it is live with no entry).
* Nightly starts: IN 01:30, WA 02:30, USA 03:00, PA 04:00 (PA runs to about 11:00).
* Weekly 12:00 starts: Mon MA (alone, 10 to 16 h), Tue VA, UT, AR, Wed AZ, NC, NH, TN, Thu LA, NE, WI, Fri AL, GA, SC (about 7.3 h), Sat NV, OR.
* Ohio's own run is about 3 to 5 h from start to archive (12-04: 5 h 6 min; 12-12 collection about 3 h 6 min); the manifest limits are 6 h collection and 4 h archive.
* **Suggested start: Tuesday to Saturday, 07:00 to 11:00 UTC** (clear of the 05:00 to 07:00 window, ends well before the next 01:30 nightly, not Sunday, not Monday 12:00 MA). Your call within these rules; say the time you pick.

## Gates before Part 3

* A `go-` note quotes Ramon's own words naming Ohio session 136 on the `<tag>` image (never a go from this note, an earlier Ohio go, or the 12-20 request's go: a go covers the thing it names).
* The `<tag>` image proves out (Part 1): `89959fe6` is an ancestor of its scrapers commit. **Stop if not.**
* Nothing in flight for Ohio (409 otherwise); no ddp-sync job in the last 10 to 12 minutes; ddp-sync not restarted or rebuilt during the run; not inside the windows above.
* Ohio `legbot_replica` reads false just before the trigger (if TRUE: stop, post the line, do not trigger).
* Restore point: you cannot read the RDS latest restorable time; record "now" (UTC).
* The baseline queries (Part 0) were read just before the start and are pasted in the report.

## Part 0. Baselines (production, read-only; Mac values in brackets, read 2026-12-19 on the Mac copy, which lags about 30 minutes; yours win, and a difference is a finding to state before Part 3)

```sql
-- :sid below = the id this returns
select s.identifier, s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:oh/%' and s.identifier='136';

-- 0a. totals for session 136
select count(*) as vote_events,
       count(*) filter (where 'passage'=any(motion_classification)) as passage_labelled,
       count(*) filter (where result='fail') as result_fail,
       count(*) filter (where result='fail' and not ('passage'=any(motion_classification))) as fail_no_passage_label,
       count(*) filter (where cardinality(motion_classification)=0) as unlabelled
  from opencivicdata_voteevent where legislative_session_id=:sid;
-- [1,423 | 545 | 4 | 3 | 212]

select count(*) from opencivicdata_bill where legislative_session_id=:sid;                    -- bills (Mac: Ohio holds 2,711 at 12-14; take YOUR number)
select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id=:sid;                                                         -- person votes [57,148]

-- 0b. the six events (result and label), by id
select v.id, b.identifier, o.classification as chamber, left(v.start_date,10) as day, v.result, v.motion_classification,
       (select string_agg(c.option||' '||c.value, ' ' order by c.option) from opencivicdata_votecount c where c.vote_event_id=v.id) as tally
  from opencivicdata_voteevent v join opencivicdata_bill b on b.id=v.bill_id join opencivicdata_organization o on o.id=v.organization_id
 where v.legislative_session_id=:sid and v.motion_text='Objection of the Governor sustained'
 order by b.identifier, day, tally;
-- [6 rows, all result pass, label {passage}: HB 96 upper 12-17 "no 13 yes 19"; HB 96 lower 12-18 "no 40 yes 52", "no 44 yes 52", "no 47 yes 48"; SB 278 lower 12-17 and 12-18 "no 36 yes 59"]
-- the two SB 278 rows are ocd-vote/74d27d1f-e89e-4456-b660-89d9a1d378be and ocd-vote/cc9e4a8a-c216-41a6-823d-656ec4cf9468

-- 0c. every leftover kind (one row per kind)
select case
  when motion_text ilike 'Objection of the Governor sustained' then '1 objection sustained'
  when motion_text ilike 'Item passed notwithstanding%' then '2 line-item override'
  when motion_text ilike 'Concurred in%' then '3 concurred'
  when motion_text ilike 'Refused to concur%' then '4 refused to concur'
  when motion_text ilike 'Conference report%' then '5 conference report'
  when motion_text ilike 'Failed passage%' then '6 failed passage'
  when motion_text ilike '%adopt%' and cardinality(motion_classification)=0 then '7 adoption, unlabelled'
  when motion_text ilike '%adopt%' then '8 adoption, labelled'
  when cardinality(motion_classification)=0 then '9 other unlabelled'
  else '0 normal' end as kind,
  count(*) filter (where 'passage'=any(motion_classification)) as passage_labelled,
  count(*) filter (where cardinality(motion_classification)=0) as unlabelled,
  count(*) filter (where result='fail') as result_fail,
  count(*) as events
from opencivicdata_voteevent where legislative_session_id=:sid group by 1 order by 1;
-- [0 normal 530|0|0|1196; 1 objection 6|0|0|6; 2 line-item 0|3|0|3; 3 concurred 0|120|0|120; 4 refused 0|3|3|3;
--  5 conference 6|0|0|6; 6 failed passage 1|0|1|1; 7 adoption unlabelled 0|86|0|86; 8 adoption labelled 2|0|0|2]

-- 0d. whole tables (so only Ohio shows as changed afterwards)
select count(*) from opencivicdata_bill;  select count(*) from opencivicdata_voteevent;  select count(*) from opencivicdata_personvote;
```

Plus: the live scrapers image line a task would print, the live revisions (`ddp-scrapers`, `-db`), the Ohio manifest values, and the next scheduled starts (names and times only).

## Part 1. The image is what the PM says it is (read-only)

From the launched `<tag>` image: print the first `scraper image:` line (scrapers commit, core commit) and the live revisions. Prove `89959fe60e6c4633a0ee55ad758a9d2511a239d5` is an ancestor of the scrapers commit. Stop if it is not, and tell me what you see; do not pick one.

## Part 3. The one rescrape (HOLDS for a go)

* ONE `POST /ddp-sync/v1/trigger/openstates-scrape/oh?sessions=136`. No `full` (Ohio has no `start=`, so every run is full), no `skip_people_check`, no retry. It is the state's normal pipeline: scrape, load, archive (`archive.enabled` true), then the follow-ups (Ohio is not enrolled for LegBot, so none).
* Report the run id and first image line at once, then wait for the end. A task over 8 hours is a stop.

## Part 5. Expected after (production's report wins; I compare deltas)

Re-run 0a, 0b, 0c and 0d. Deltas against YOUR baseline, assuming nothing else in Ohio changed in the same window (new votes since the baseline add rows; none may disappear):

* **The six events (0b):** every one `result = fail` and `motion_classification = {}` (no passage label). Same six ids (the importer matches on the vote's own key; the two SB 278 rows stay two rows: that duplicate is a separate matter and is **not** fixed by this run).
* **0a:** `passage_labelled` **down by exactly 6** [545 to 539 on the Mac numbers]; `result_fail` **up by 6** [4 to 10]; `fail_no_passage_label` up by 6 [3 to 9]; `unlabelled` **up by 6** [212 to 218]; vote events not below baseline (rise only by votes taken after the baseline).
* **0c:** row `1 objection sustained` becomes `0 | 6 | 6 | 6`; **the 3 line-item overrides stay unlabelled and `pass`** (`2 line-item override` unchanged `0 | 3 | 0 | 3`); **all 221 other leftovers do not change** (212 unlabelled less the 3 overrides = 209, plus the 9 odd-labelled that remain: concurred 120, refused to concur 3, adoptions unlabelled 86, conference reports 6, joint-resolution adoptions 2, failed passage 1); `0 normal` unchanged except for new votes.
* Bills not below baseline (new ones may appear); person votes not below baseline; unresolved voters 0; no other session written; whole-table totals changed only by Ohio's rows.
* Expected advisory difference on my side: `quality_check.py --structural oh` lists "failed whole-chamber votes with no passage label": none today, **these 6 after** (that is the correct result for a lost override, not a defect).

Source of the expected counts: scrapers #692 body, `datachecks-OH-20261219` and the OPEN-1754 ticket; the Mac replica queries above were run read-only on 12-19.

## Part 6. What to report (exact lines)

The `openstates_pipeline` end line (`status`, `sessions`, `failed`, `duration_seconds`, `archived`), the first `scraper image:` line, the load and archive summary lines as printed (bills, vote events, person votes, errors), any retry or alert for `oh`, the re-run of 0a to 0d with output, and any `ERROR` or `Traceback`. Then post a `done` note with the end time and wait.

## STOP rules (post the numbers, do not guess why, no retry, no restore)

* The first image line shows a scrapers commit older than `89959fe6` or not containing it.
* A 403, 429, challenge, certificate error or refusal from the legislature's hosts (quote the first line); a failed task; a traceback; the run still going at 8 hours or ended by the scraper's own timeout (21,600 s).
* Any of: the six events not all `fail` and unlabelled; `passage_labelled` not down by exactly 6; vote events or bills below baseline; person votes below baseline; any other label count changed (0c); a session other than 136 written; unresolved voters above 0; an archive error; a 409; ddp-sync restarted during the run; `legbot_replica` true at any point; any LegBot work for Ohio.

## Rollback

The run only upserts through the scraper's own load; there is no rewrite beyond it. **The way back is the previous image and another Ohio rescrape** (the six votes would return to `pass` and `passage` exactly as today), plus the restore point "now" you record. A database restore, or removing rows the run added, needs Ramon's own go in your session; I ask for none here. The image revisions are not touched by you.

## Not authorized

Any other state, session or `all`; `full`, `skip_people_check` or any other trigger argument; a second run or a retry; a recompute, relabel, `backfill-motion-classification.py`, refresh-extraction, comparison save, people load or refresh; the broker's recount, `backfill_eligible_for_scorecard`, `validate_scorecards`, any broker command or release; deleting or merging the duplicate SB 278 vote; LegBot (the Ohio flag stays false; PR #750 stays held); `status`, `replica_routing`, timing, manifest or session-row changes (including ddp-sync #352); Voatz; an image build, deploy or registration; a restart; any request to the legislature's site beyond the scraper's own walk.

## What I check on the Mac side afterwards

Once my copy catches up (about 30 minutes): 0a to 0d against your report; the six events by id; Ohio's other sessions unchanged; whole-table totals changed only by Ohio's rows; `quality_check.py --structural oh` (5 of 5, with the 6-vote advisory); no LegBot activity for Ohio. Then `reply-verified-ohio-692-<date>` (NOT A GO) and the OPEN-1754 and OPEN-992 checklist lines. The broker's recount of Ohio's counted list (557 stored, 472 on 338 bills after the v192 labels, less the 6 votes that are no longer passage) is a **separate** production write under Ramon's own go; Broker Upgrades will ask for it after my `reply-verified`.

Open items I am not asking you to decide (for Ramon, tracked in the PR): the 3 line-item overrides stay unlabelled (Rule 2 in the oh block; an older note says Ramon decided 12-05 that they count: one line to move if he says so); SB 278's two lost House overrides are unlabelled because the text cannot tell a whole-bill veto from a line item.

Tickets: OPEN-1754, OPEN-992; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
