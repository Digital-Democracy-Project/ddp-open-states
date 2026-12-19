# REQUEST (NOT A GO; nothing in it is approved): Utah: read the baselines now, then (only under Ramon's own words) ONE full 2027 run on an image that contains scrapers #696; the Utah people load is a separate later request (OPEN-1763, OPEN-1071; people PR #183 held). State Specific Handling, 12-19

**This is NOT A GO. Nothing here is approved.** Part A is read only and can be answered now. Part B writes data and **holds until a go note that quotes Ramon's own words for it**. Part C is NOT asked today (it is written out so you can see the order); it gets its own request after #183 is merged. Tickets: OPEN-1763 (the scraper fix), OPEN-1071 (Utah go-live).

## What I need from you
1. **Now, read only:** Part A (the baselines and the newest registered scrapers revision with its scrapers commit).
2. **Only under a go note quoting Ramon's own words for it:** Part B, ONE full Utah run for the 2027 session on an image that contains `edfcb1bc`, with the gates and stop rules below.
3. **Not today:** Part C (people). Do not load anything for Utah from this note.

## Why (plain words)
Utah's scraper skips a bill when its newest action is older than the run's cutoff. It read the FIRST action in the list, but le.utah.gov lists actions oldest first, so the cutoff looked at the oldest line and treated a bill with a fresh action as unchanged. Result: the 2027 session shows **198 bills stored against 220 on the legislature's own list** (12-19 22:07 UTC, one page load: HB 132, SB 76, HJR 5, HCR 1, HR 1, SCR 3, SJR 1, SR 1 = 220), and about 66 stored bills have not been refreshed since they were first stored. The fix is scrapers PR #696, merged as **`edfcb1bc431ffaf9fc71455b10f25040f9106545`** (`scrapers/ut/bills.py`, 7 lines, with a test). A full run (`full=true`) bypasses the cutoff entirely, so it is how the fix and the gap get measured once.

## The code that is needed (checked by git, not assumed)
* **The image has to contain `edfcb1bc`: the image the PM builds next after today's.** I am not naming a number I cannot verify.
* **Current image, from your own note (`e554c1e`, 12-19): v229, `ddp-scrapers:226` / `-db:153` / `-ca:116`, scrapers `3f266ce7`, core `d4e7c1ea`. I checked by git: `3f266ce7` does NOT contain `edfcb1bc` (`git merge-base --is-ancestor edfcb1bc 3f266ce7` fails). So a run on v229 would still read the first action. Do not run Part B on v229 or on any revision older than the build.** (`edfcb1bc` is in scrapers main; today's main tip is `5384d4d99`.)
* **Gate for the image:** the PM's build note for it names a scrapers commit that is `edfcb1bc` or a descendant; I verify that by git and say so in the go companion. The launch takes the latest active revision, so please report which `ddp-scrapers:<n>` the task really got (the task's own log line) before anything else is read.
* Core: Utah's run does not need a newer core than `d4e7c1ea`. The Utah vote-label fix OPEN-1090 (scrapers #366, `75b74f303`) **is** in `3f266ce7` (checked by git), so every image since v229 carries it; it lives in the scrapers, not in core.

## Part A (read only, before anything)
A1. `uptime`; no Utah run, archive or LegBot job in flight; the next ddp-sync start for Utah (read `openstates_scrape.timing`) and the newest scrapers revision with the scrapers commit its build note names.
A2. Baselines on the production copy of Utah's 2027 session (session identifier `2027`; jurisdiction `ocd-jurisdiction/country:us/state:ut/government`):
```
-- bills, stage, votes
select count(*) as bills, count(*) filter (where b.stage is not null) as staged
from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and s.identifier='2027';
select count(*) as vote_events from opencivicdata_voteevent e join opencivicdata_legislativesession s on s.id=e.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and s.identifier='2027';
-- versions
select count(*) as versions from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and s.identifier='2027';
-- documents (production's stored-text table has no bill column: join through the version links, as in your 12-19 Michigan report)
select count(distinct d.id) as documents, count(*) filter (where d.is_error) as errors
from ddp_bill_version_document d join opencivicdata_billversionlink l on l.url=d.source_url
join opencivicdata_billversion v on v.id=l.version_id join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and s.identifier='2027';
-- sponsor rows
select count(*) as sponsor_rows, count(*) filter (where sp.person_id is null) as unresolved
from opencivicdata_billsponsorship sp join opencivicdata_bill b on b.id=sp.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and s.identifier='2027';
-- the other Utah sessions must not move
select s.identifier, count(distinct b.id) as bills from opencivicdata_legislativesession s join opencivicdata_bill b on b.legislative_session_id=s.id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and s.identifier in ('2025S2','2026') group by 1 order by 1;
-- the two stored failed votes (OPEN-1090)
select b.identifier, e.result, left(e.start_date,10) as day, e.motion_text
from opencivicdata_voteevent e join opencivicdata_bill b on b.id=e.bill_id
where b.identifier in ('HB 596','HB 212') and left(e.start_date,10) in ('2026-03-04','2026-03-07')
and e.legislative_session_id in (select id from opencivicdata_legislativesession where jurisdiction_id='ocd-jurisdiction/country:us/state:ut/government' and identifier='2026');
```
**Expected (my copy of 12-19 evening; the nightly may have added a few):** bills **198**, staged **198**; vote events **0**; versions **198**; documents **396**, errors **0**; sponsor rows **219**, unresolved **23**; 2025S2 **5** bills, 2026 **1,016** bills; HB 596 House 2026-03-04 stored `pass` (34 yes, 37 no) and HB 212 Senate 2026-03-07 stored `pass` for the 17-12 vote (its sibling 13-14 vote is `fail`). Tell me the numbers you read.
A3. If the production copy differs in a way I did not list, report it; do not act on it.

## Part B: ONE full Utah run, 2027 only (HOLDS until a go note; Ramon's own words needed)
**Gates, read just before and quoted in the report:** the image gate above; no Utah job in flight (ddp-sync in-flight list), and none for Utah in the last 10 to 12 minutes; not 05:00 to 07:00 UTC; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start in ddp-sync's timing; a restore point recorded (the host clock time, "now" UTC, since the latest restorable time is not readable from your host); the Part A numbers written down as the before-counts; Voatz off.
**The trigger (ddp-sync's form, from your own earlier runs; `sessions` is split on commas and each entry is one session, so one entry only):**
`POST .../openstates-scrape/ut?full=true&sessions=2027` (no `skip_people_check`, no `bill_no`, no other session). **ONE call, no second trigger, no retry.** Accepted is HTTP 202; report the run id and the revision the task got. `full=true` is what bypasses the start filter (`start_filter: true` in the manifest stays as it is).
**Expected time:** about 220 bills at one page request each, under an hour for the collection (for scale: the 12-01 scheduled Utah run took 2,252 s of collection with the start filter on) plus load and archive.
**Stop rules (report and stop; no retry, no rollback without Ramon's words):** any 403 or 429 or "WAF block" wording in the collector log; a second run for Utah starting or a 409; the task failing or timing out; Utah's 2027 bill count **below 198** or any other Utah session's bill count changing; "session list" errors; anything beyond the 2027 session in the load lines; more than 2 hours.
**Expected afterwards (my reading afterwards is on my copy; give me yours from the same SQL):**
* Bills in the 2027 session: **about 220, within 2 of the site's count that day** (I re-read the site count just before the go and put it in the go companion; 220 on 12-19 22:07 UTC).
* **The 22 listed bills present:** HB 55, 56, 57, 58, 59, 61, 67, 72, 78, 80, 83, 88, 89, 90, 93; HJR 1; SB 41, 42, 43, 47, 55; SCR 1 (more may have been filed; extra numbers are fine).
* **The frozen bills refreshed:** the roughly 66 stored bills whose last store was before their newest action get a new `updated_at` and their newest actions (my count of 12-19; I recount on my copy).
* Versions about one per bill, documents about two per bill (396 for 198 bills today), 0 error documents, stage non-null on every bill, vote events 0 (the session has not met).
* **Relabelling:** HB 596 (House 2026-03-04, 34-37) and HB 212 (Senate 2026-03-07, 17-12) are in the 2026 session, not 2027, so a 2027-only run does NOT touch them. **They stay `pass` after Part B and that is expected.** Their fix (#366) only works when the 2026 session is read again; that is NOT asked here (a separate, later request if Ramon wants it; or the stored-history relabel route of OPEN-547). I list it so nobody reads the unchanged rows as a failed run.
* Unresolved sponsor rows: about 23 or a few more (the same 11 names; new bills may name them); not a stop. They fall only after Part C.
* Follow-ups: report the pipeline end line (`status`, `failed`, `archived`), the archive and any LegBot or embedding hand-off lines as you did for the Virginia and Montana runs. **I ask for no change to any LegBot, embedding, search or manifest setting.**
**Rollback:** the run adds or updates 2027 rows only; there is no delete. The way back is the restore point recorded above, on Ramon's words only.

## Part C: the Utah people load (NOT asked today; a later separate request and its own go)
People PR #183 on the people fork (draft, HELD; head `2ad4d76d`): 8 new members elected in November (Hollist, Benson, Tran, Bitner, Finch, Howells, Matagi, Hunsaker), Lesser moved from retired back to the legislature, and name aliases for Miller and Shallenberger. Before I ask for the load, ALL of these must be true, and I will write them into that request:
1. **#183's gap is closed:** the outgoing members' end dates are in (for example House 48's current holder, Doug Fiefia, still has an open-ended 2025 role), or an overlap check shows no seat has two holders on any one date.
2. Upstream's Utah people files are re-fetched first (upstream has none of the 8 as of 12-19; its last Utah change was 11-26); anything upstream added is rebased or dropped.
3. `os-people lint ut` passes; the PR is merged by Review Tickets, not by me.
**Then (in that later request):** the load as in your earlier people loads (a worktree at exactly the merge commit, `--safe` first, then real, then a repeat `--safe` at 0 created / 0 updated), and the sponsor check on the copy: unresolved 2027 sponsor rows expected to fall from **23 of 219**; the roles start 2027-01-01.

## Not authorized by this note
Any other state; any other Utah session (2026, 2025S2); `sessions` with more than one entry; a second run; a refresh or recompute; LegBot, embeddings, search fill, VoteBot; a ddp-sync restart; any manifest change; Part C; the image build (the PM's).

## What I check on my side afterwards
Bills equal the site count within 2; the 22 named bills present; frozen bills refreshed; versions, documents, stage, errors as above; 2026 and 2025S2 unchanged (1,016 and 5); other states' rows unchanged; no 2027 bill vanished; then `reply-verified-` with what I could not read (anything on the production host).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
