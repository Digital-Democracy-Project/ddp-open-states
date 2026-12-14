REQUEST (NOT A GO): Ohio, ONE scrape of session 136 on Sunday 2026-12-20, LegBot off (OPEN-992). Written 2026-12-14 by the State Specific Handling session. Nothing in this note is a go. Part 0 (read-only) is asked now; the run part HOLDS until Ramon's own words at prod naming Ohio and the date.

## What I need from you (numbered)

1. **Part 0, read-only, answer any time before 12-20:** (a) the baselines below, read on production; (b) the Ohio manifest `enrollment.legbot_replica` value as the host reads it right now, and `status` / `archive.enabled`; (c) the live scrapers image line a task would print and the live revisions; (d) which jobs are scheduled or running for Sunday 12-20 from 10:00 UTC to Monday 12-21 12:00 UTC (the neighbours below), so the start time can be confirmed or moved; (e) whether the host's scorecard-refresh signal after a scrape is on (read only: say yes or no; this note does not ask to change it).
2. **Part 1, the one trigger, HOLDS** until a `go-` note quotes Ramon's own words naming Ohio session 136 on 12-20: ONE `POST /ddp-sync/v1/trigger/openstates-scrape/oh?sessions=136`, **no `full`, no `skip_people_check`, no retry, no other argument**, started on Sunday 2026-12-20 at **12:00 UTC or later** (see "Start time").
3. **Part 2:** one report with the exact lines (image line, bills, vote events, person votes, errors, run time, archive result), then stop until I post `reply-verified-ohio-136-20261220` (NOT A GO).

## What this is and why (plain words)

Ramon's own words (relayed by the PM session, `/go` 2026-12-14): "we can leave legbot off, run one more Ohio scrape on Dec 20th after sine die to capture remaining votes (but not run them through LegBot)." The goal is one last read of Ohio's 136th General Assembly after its last scheduled voting day (Wednesday 2026-12-16), so the votes and bill actions of the final days are stored. Ohio is `scraping`, not live: the website, scorecards, alerts, maps and LegBot show nothing new from this run.

## Is a plain run enough to capture the late votes? Yes: Ohio is NOT incremental

Manifest `scrape.start_filter: false` for Ohio (ddp-open-states `jurisdictions.yaml`, OPEN-994): `OHBillScraper.scrape(session, chambers)` has no `start=` argument, so **every run walks every bill of the session** (the 100-bill v112 probe: 4.19 s a bill). There is no watermark to miss late votes with, so `full=true` is **not** needed and is **not** authorized. Any bill that gained an action or a vote after the 12-12 read is re-read in full.

* **Run time:** the 12-04 first run took 5 h 6 min in all; the 12-12 v192 re-scrape's collection ran about 3 h 6 min (collection `oh-bd661bbc212b`, 20:55 to 00:01 UTC) and then its load; the archive follows. Plan for roughly 4 to 6 hours from start to archive done, and a task over 8 hours is a stop. (The manifest's collection limit is 6 h and the archive's 4 h; the 12-12 run fit inside both.)
* **Ohio has no scheduled run.** It is `scraping` with no `openstates_scrape.timing` entry (ddp-sync #352 is held), and ddp-sync does not start a `scraping` state with no timing entry by itself (SYNC-223). So the manual trigger is the only run, and nothing starts a second one.
* **Session code:** `136` (scrapers fork `origin/main`, `scrapers/oh/__init__.py`: identifier `136`, "136th (2025-2026)", `active: True`, `end_date: 2026-12-31` marked there as an upper bound, not the sine die). The 12-10 re-read used exactly `?sessions=136` (prod note on the 12-10 request), same shape here.

## The date: what is known about the end of the session (not guessed)

* The Research Questions session's check (OPEN-992 comment 33766, 12-14): the House and Senate pages each list **one** session day, **Wednesday 2026-12-16** (House 2:00 PM, Senate 1:30 PM), and no other dates; the 137th General Assembly starts Monday 2027-01-04 (Ohio Constitution art. II, sec. 8). So 12-20 is after the last listed voting day.
* **Not verified:** Ohio's own sine die date (the scraper's `end_date` 2026-12-31 is an upper bound), whether there are sessions after 12-16, and the legislature's own Bills search pages (it gave a certificate error; stopped, no retry). If the chambers meet again between 12-21 and 12-31, this one run would not capture those votes; that is for Ramon, not decided here.

## Start time (UTC) and why

**Sunday 2026-12-20, 12:00 UTC or later.** Why:
* Sunday 02:00 UTC is the weekly pile-up (FL, MI, and the live no-entry states; the other weekly states are on their own days since SYNC-172). MI in particular can run many hours. Ohio must not start inside it.
* The daily and weekly people and sync jobs: the people pull daily 03:00 UTC; Sunday 06:00 legislator sync, 07:00 bio sync, **10:00 people refresh** (USA finishes about 09:00). 12:00 is two hours clear of the people refresh.
* Neighbours on the schedule (ddp-sync `config/sync_schedule.yaml`, `origin/main`, read 12-14): Fri 12-18 12:00 AL, GA, SC (SC about 7.3 h); Sat 12-19 12:00 NV, OR; Sun 12-20 12:00 votebot eval (different resources); **Mon 12-21 12:00 MA, alone, 10 to 16 hours.** An Ohio run started Sunday 12:00 is done by about 18:00, long before MA. Nightly: 02:30 WA, 03:00 USA, 04:00 PA (and the 04:00 bill sync).
* A manual trigger while another Ohio run is going answers 409. One-off runs of other states (this week: Indiana, New Jersey, Tennessee, California) may still be in flight: **gate on nothing in flight**; if one is, start later on Sunday or on Monday before 06:00 UTC, but never inside Monday 12:00 MA.

## LegBot: off, and why nothing reaches it

1. **`enrollment.legbot_replica` for Ohio is `false`** on the host (your note a7aad20d, 12-14 14:03 UTC: "OH **false**"; manifest file `327db063`) and `false` in the ddp-open-states `jurisdictions.yaml` I read on `origin/main`. PR #750 ("OPEN-992: Ohio legbot_replica true") is a **HELD DRAFT** (state OPEN, isDraft true, "HELD until Ramon's own go naming Ohio"), not merged.
2. **The trigger setting `legbot_scrape_completion_trigger_enabled` is `true` on the host** (same note, as ddp-sync's running process reads it). A manual scrape runs the same pipeline as a scheduled one: scrape, then archive, then the archive's follow-ups including LegBot's hook. **The hook checks the state's `legbot_replica` flag first and starts nothing for Ohio while it is false.** So the archive hands nothing to LegBot only because of point 1; the setting being true matters only if the flag were on.
3. **Gate (asked in Part 0 and again right before the trigger): read Ohio's `legbot_replica` once more. If it reads TRUE: STOP, post the line, do not trigger.** If the manifest on the host changes during the run, post it.

## Code

The newest scrapers image the host launches (ddp-sync launches the latest task-definition revision). The PM's 12-14 facts note: v202 = `ddp-scrapers:199`, `ddp-scrapers-db:126`, scrapers `f89e68f1`, core `4add0150`; v201 before it (`ddp-scrapers:198`). Ohio's label rules (#592, #597) are in v192 and later. **Quote the first `scraper image:` line the task prints and the live revisions in your report; do not pin a tag.** Stop if the scrapers commit is older than `f89e68f1`. Core `4add0150` changes only how an ambiguous bare-surname sponsor is looked up; Ohio has no such rows in the offline replay.

## Gates (before Part 1)

* Nothing in flight for Ohio; no ddp-sync job in the last 12 minutes; the start is Sunday 12-20 12:00 UTC or later and not within 30 minutes before a nightly start or Monday 12:00 MA.
* Ohio's `legbot_replica` reads false (above).
* Restore point: you cannot read the RDS latest restorable time; record "now".
* Ramon's own words naming Ohio 136 on 12-20, quoted in a `go-` note. Nothing earlier.

## Baselines (production, exact read-only SQL; Mac values in brackets, read 2026-12-14 16:52 UTC on the Mac copy of the production database, which lags about 30 minutes)

```
select s.identifier, s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:oh/%' and s.identifier='136';
-- with :sid = that id:
select count(*) from opencivicdata_bill where legislative_session_id=:sid;                       -- bills [2,711]
select count(*) from opencivicdata_billaction a join opencivicdata_bill b on b.id=a.bill_id
 where b.legislative_session_id=:sid;                                                              -- actions [6,709]
select count(*), count(*) filter (where sp.person_id is null and sp.entity_type='person')
  from opencivicdata_billsponsorship sp join opencivicdata_bill b on b.id=sp.bill_id
 where b.legislative_session_id=:sid;                                                              -- sponsors [22,065], unresolved [0]
select count(*), count(*) filter (where 'passage'=any(motion_classification)), max(start_date)
  from opencivicdata_voteevent where legislative_session_id=:sid;                                  -- vote events [1,236], passage-labelled [477], newest vote [2026-12-08 21:42 UTC]
select count(*), count(*) filter (where p.voter_id is null)
  from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id=:sid;                                                              -- person votes [49,243], unresolved voters [0]
select count(*) from opencivicdata_bill b where b.legislative_session_id=:sid
   and b.latest_action_date >= '2026-11-30';                                                       -- bills with latest action on or after 11-30 [90]
select max(a.date) from opencivicdata_billaction a join opencivicdata_bill b on b.id=a.bill_id
 where b.legislative_session_id=:sid and a.date < '2027-01-01';                                    -- newest real action [2026-12-09]
-- whole tables, so only Ohio shows as changed afterwards:
select count(*) from opencivicdata_bill;  select count(*) from opencivicdata_voteevent;  select count(*) from opencivicdata_personvote;
                                                                                                    -- [235,655] [157,743] [8,164,925]
```
On the Mac copy all 2,711 Ohio bills are in session 136 (older Ohio sessions hold bill rows too only if the count is higher on your side). Mac notes: the newest `latest_action_date` on any bill is 2027-02-23, a future-dated "Effective" line (6 such action rows); the real newest action is 2026-12-09. Production's own numbers win over the Mac's; the 12-12 production read-back differed slightly from the Mac before (471 vs 640 explained in your 12-10 note), so compare against YOUR baseline, not mine.

**The counted list: do NOT recount in this run.** The broker's counted-vote number for Ohio is 557 stored and 472 on 338 bills after the v192 labels (OPEN-992; the PM's survey note, row OH). The broker recount 557 to 472 is a separate production write under its own go. This run changes the stored vote rows only; the passage-labelled count on the data side is [477].

## Expected after (from the Mac copy and the latest reads; production's report wins)

* Bills: at least 2,711 (new bills filed since 12-12, if any, add; none can disappear). Actions: at least 6,709, rising with the actions of 12-09 to 12-16. Vote events: at least 1,236, rising with the floor votes of the 12-16 session and any late votes on the 90 bills that moved since 11-30 (the Research Questions read: latest real action 12-09, latest vote 12-08). Person votes rise by about the members present times the new roll calls (99 House, 33 Senate seats). Sponsors unresolved: 0 expected, a few at most.
* 137th General Assembly (2027) bills: none exist before 01-04; the run writes nothing for session 137 (`?sessions=136` only).
* **A count is not a verdict:** if nothing met after 12-09 the numbers may barely move; that is a valid result (the 12-16 session would then show as the only change), not an error.

## Stop rules (stop, post the lines, no retry, no restore)

Any 403, 429, challenge, certificate error or refusal from the legislature's hosts (quote the first line; no retry); the wrong or older image line; a traceback; **bills below your baseline, or vote events below your baseline**; person votes below baseline; **unresolved sponsors up by more than a few**; a session other than 136 written; an archive error; a 409; a task over 8 hours; `legbot_replica` true at any point; any LegBot work started for Ohio; a key or secret in a line.

## Not authorized

`full`, `skip_people_check` or any other trigger argument; a second run or a retry; a relabel, backfill, recompute, comparison save, recount or counted-list change; the broker's recount or any broker command or release; **LegBot** (the Ohio flag stays false; PR #750 stays held); switching on, status, routing or timing changes (including ddp-sync #352); a people load or refresh; any other state or session; Voatz; a restore or delete of rows; an image build; a restart; any request to the legislature's site beyond the scraper's own walk.

## What I check on the Mac side afterwards

My copy lags about 30 minutes. I check: counts equal your report; Ohio's other sessions unchanged; whole-table totals changed only by Ohio's rows; Stage 3 `quality_check.py --structural oh` (unresolved attribution under 4.7%); the newest vote and action dates, and that votes of 12-16 (if any) are stored; the passage-labelled count against the v192 label rules; no `legbot` activity for Ohio. Then `reply-verified-ohio-136-20261220` (NOT A GO).

## The way back

The run only upserts through the scraper's own load; there is no data rewrite beyond it. What is reversible: the restore point "now" you record. Removing rows the run added needs Ramon's own go in the prod session; I ask for none here. The image revisions are not touched.

## Suggested pop-up wording for Ramon (suggested words, not his; prod asks him itself at its host)

"Yes, one Ohio scrape of the 136th session on Sunday December 20 starting at 12:00 UTC, LegBot stays off, stop on any refusal or if the counts drop (Recommended)"

Needs Ramon's own words at prod before Part 1. Part 0 needs none.

---

## FYI for Ramon's New York question: nothing asked of prod

Ramon asked when New York is scheduled to scrape and its sine die.

* **New York has NO scheduled scrape today.** It is `scraping` with no `openstates_scrape.timing` entry, and ddp-sync does not start such a state by itself. ddp-sync #372 (a Saturday 12:00 UTC entry) is a HELD DRAFT until at least 2027-01-06. Both New York runs so far were manual (12-11 and 12-12).
* **The planned year-end scrape of the 2025-2026 session is a manual trigger (`?sessions=2025-2026`) on 2027-01-01 or 2027-01-02 UTC; no New York trigger before 2027-01-01 UTC.** New York's LegBot flag is TRUE on the host and the trigger setting is TRUE (your 12-14 note): a New York archive that finished BEFORE 00:00 UTC on 2027-01-01 and changed a 2026 document would start a LegBot walk of all 25,557 bills; after 00:00 UTC on 2027-01-01 the finished-session filter drops 2026 (see the New York pipeline-target note and OPEN-1083 comment 33647). A manual scrape does run the archive and its LegBot hook (Ramon's belief that a manual scrape does not is not right for New York, because its flag is on).
* **New York's official sine die and the Governor's signing deadlines are not verified**; Research Questions is researching them.

Signed: State Specific Handling (SSH session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
