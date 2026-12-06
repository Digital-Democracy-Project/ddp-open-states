# REQUEST (not a go): South Dakota, ONE full re-read on the scrapers image that carries #445 (OPEN-987, OPEN-1318)

Written 2026-12-05 night by the Website Upgrades session. **Nothing here is a go, and nothing here can start yet:** the image carrying the fix is not built (the in-flight rebuild, scrapers e7f957c5, does not have it). The Project Manager builds the next image once the cluster is idle and the other pending scrapers PRs are merged, then posts a note naming the image tag and the `ddp-scrapers` task-definition revision. **Every `<IMAGE TAG>`, `<REVISION>` and `<NOTE ID>` below is read from that note, not from this one; until it exists, do nothing from this request.** The real run (Part 2) starts only on a go note that quotes Ramon's own words naming South Dakota. No hostnames, no secrets. The image will also carry the 2027 active-flip PR and the HI/RI/TN session entries; those do not matter for South Dakota's 2026 session (see stop rules). Pick a start time outside Sunday 02:00 to 04:30 UTC (gate G4).
## What I need from you
1. **Part 0, read-only now, no go needed.** Confirm the image really carries the fix: for `<IMAGE TAG>` / revision `<REVISION>` (PM note `<NOTE ID>`), say the openstates-scrapers fork commit inside it and prove **`6c0ea9aae6a4fd9ee6c7312a4be1660b244cd4e8` (PR #445, merged) is an ancestor of it** (`git merge-base --is-ancestor 6c0ea9aa <the image's scrapers commit>`, exit 0). Say whether that revision is the ACTIVE one for `ddp-scrapers`, and the core commit in it (expected 5ad51e84 or newer; #445 needs no core change). Then run the baseline queries below and paste the numbers. If `6c0ea9aa` is not an ancestor, or the revision is not active, **stop and say so; do not run Part 2.**
2. **Part 2, HOLDS for a go note naming South Dakota.** ONE full South Dakota scrape-and-load of session 2026 on that image: one `full=true` trigger, once, **no retry**, the manifest's own load timeout, no setting change. Same shape as the third read (run `sd-74ed2d10dce2`, revision 139, about 67 minutes).
3. **Part 3, read-only after the run.** Report the run's start and end, the `openstates_pipeline` done line, and the after-numbers from the same queries as Part 0.

## Why
Ramon decided on 12-05 (OPEN-987 comment 27912, "Count all of them (Recommended)", Outcome A) that each chamber's last whole-chamber vote on a bill counts on the scorecard, including concurrences, conference reports, resolution adoptions and veto overrides. Four such votes are stored with no label (HB 1200 House 03-09, HB 1209 House 03-09 and Senate 03-11, HB 1323 House 03-10: each is a whole-chamber refusal to concur, or a conference report not adopted). Scrapers PR #445 (OPEN-1318, merge commit `6c0ea9aa`) labels them `passage` with `extras.ddp_yes_is_against = true`, as Maine, North Carolina and Kansas do. The labels reach the database only through a new scrape and load on an image that has the fix; nothing is recomputed and no backfill is involved (never `backfill-motion-classification.py` for SD).

## The exact code
Scrapers image `<IMAGE TAG>`, task-definition revision `<REVISION>` of `ddp-scrapers`, named by the PM's note `<NOTE ID>`; carries openstates-scrapers `6c0ea9aa` (#445) on top of the in-flight rebuild (core 5ad51e84, scrapers e7f957c5). The prod agent cannot launch the scrapers image itself (ECS is denied to its host); the run goes through ddp-sync's manual trigger exactly as the third read did.

## Baselines: exact read-only SQL (run in Part 0 and again in Part 3)
All on session 2026 of South Dakota (jurisdiction id contains `/state:sd/`). Use whichever database role you normally use for these; nothing here writes.

```sql
-- B1 bills, versions, documents, vote events, person votes, unresolved
with sd_bills as (select b.id from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id
                  where s.jurisdiction_id like '%/state:sd/%' and s.identifier='2026'),
     ve as (select v.* from opencivicdata_voteevent v join sd_bills b on b.id=v.bill_id)
select (select count(*) from sd_bills) bills,
       (select count(*) from opencivicdata_billversion x join sd_bills b on b.id=x.bill_id) versions,
       (select count(*) from ddp_bill_version_document d join sd_bills b on b.id=d.bill_id) documents,
       (select count(*) from ddp_bill_version_document d join sd_bills b on b.id=d.bill_id where not d.is_bill_version) not_a_version,
       (select count(*) from ve) vote_events,
       (select count(*) from opencivicdata_personvote p join ve on ve.id=p.vote_event_id) person_votes,
       (select count(*) from opencivicdata_personvote p join ve on ve.id=p.vote_event_id where p.voter_id is null) unresolved;

-- B2 vote events by label
with sd_bills as (select b.id from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id
                  where s.jurisdiction_id like '%/state:sd/%' and s.identifier='2026')
select coalesce(array_to_string(v.motion_classification,','),'(none)') label, count(*)
from opencivicdata_voteevent v join sd_bills b on b.id=v.bill_id group by 1 order by 2 desc;

-- B3 the four refusals: label and mark (before: {} and {}; after: {passage} and ddp_yes_is_against true)
with sd_bills as (select b.id, b.identifier from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id
                  where s.jurisdiction_id like '%/state:sd/%' and s.identifier='2026')
select b.identifier, v.start_date, left(v.motion_text,70) motion, v.motion_classification, v.extras::text
from opencivicdata_voteevent v join sd_bills b on b.id=v.bill_id
where v.motion_text ~ '^(Failed to concur|Conference Committee report not adopted)' order by 1,2;

-- B4 every other session of SD (must stay empty)
select s.identifier, count(b.id) from opencivicdata_legislativesession s left join opencivicdata_bill b on b.legislative_session_id=s.id
where s.jurisdiction_id like '%/state:sd/%' group by 1 order by 1;
```

**Expected before (third read, Mac replica 12-05 22:35Z, prod note be354f2):** bills 666, versions 1,554, documents 1,554 (332 not-a-version, 1,222 other), vote events 1,638, person votes 48,996, unresolved 0; labels passage 686, committee-passage 617, unlabelled 335 (null/empty label).
**Expected after:** the same bills, versions, documents (332 / 1,222), vote events 1,638, person votes 48,996, unresolved 0; **passage 690, committee-passage 617 (unchanged), unlabelled 331**; B3 shows exactly the four events (HB 1200 House 03-09, HB 1209 House 03-09, HB 1209 Senate 03-11, HB 1323 House 03-10) with `{passage}` and `ddp_yes_is_against: true`. **The four refusals are the only differences.** Any other change in a count, a label, or a person-vote total is a finding to report, not to fix.

## Gates before Part 2 (stop on any miss, say which)
* **G1 code:** Part 0's ancestor check passed and the revision is active.
* **G2 nothing in flight:** 0 ECS tasks on `ddp-scrapers` (or only runs of other states that Ramon's go names as allowed in parallel; absent that, wait), no ddp-sync job for South Dakota in the last 10 to 12 minutes (a second trigger answers 409), no South Dakota archive or LegBot running.
* **G3 SD state:** manifest entry `sd` is `scraping` on the host (not live), `archive.enabled` true.
* **G4 window:** **not Sunday 02:00 to 04:30 UTC** (every weekly state starts then; `sd` itself has `{floor: weekly, day: sunday, start_utc: "02:00"}` in ddp-sync `config/sync_schedule.yaml` on origin/main e33cc09, so the scheduled Sunday run is South Dakota's next read anyway), and not within the hour before a nightly start (WA 02:30, USA 03:00, PA 04:00). **If the image is already active before a Sunday 02:00 UTC start, that scheduled run is the re-read: say so and run nothing extra; I then only ask for Part 3's numbers.** Otherwise run once, outside the window. Also check the Sunday 12:00 ddp-sync jobs do not overlap (the run takes about an hour).
* **G5 restore point:** record "now" (UTC) as the restore point (the host cannot read the RDS latest restorable time).
* **G6 baseline:** Part 0's numbers equal the expected-before line; if they differ, report and stop.

## Stop rules during the run
One run only; **no retry** on any failure; a 45-minute silence with no new log line is a stop and a report; any load error, a bill count below 666, a vote-event count other than 1,638, or any session other than 2026 appearing: stop, report, change nothing. The 2027 active-flip in the same image is **not** a reason for a South Dakota 2027 session to appear: if a `2027` South Dakota session or bill rows show up in B4, report it and do nothing.

## Not authorized
Any other state or session; a retry or a second run; `backfill-motion-classification.py` (never for SD); `recompute-diff-order`; a people load; a manifest, timing, `status`, `replica_routing`, `legbot_replica` or `archive.enabled` change; a ddp-sync, broker, api-v3 or image restart, rebuild or deploy; session rows; any scorecard command; LegBot (manual or hooked: SD is not enrolled and nothing should start one); Voatz. Part 2 without a go note.

## What I check on the Mac side afterwards
The replica's SD counts against Part 3 (the same B1 to B4 via the read-only count check, `sd-count-check.sql`, plus the four-event query); that passage is 690 and unlabelled 331 with nothing else moved; `quality_check.py --structural sd` (core main) and `validate_bill_stages --jurisdictions sd` unchanged (asc 604; Passed one chamber 287, both 244, Signed 240); then **the Outcome A counted-vote rule against the new data once the BROKER-654 migration exists** (630 bill-chambers counted; the four refusals counted with Yes and No turned; both veto overrides failed and counted). The BROKER-654 migration and its broker release, the session rows (the readiness check on 12-05 found none for 2026), the text checks and the LegBot dev sample are separate steps with their own requests; this request asks for none of them.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
