# REQUEST (NOT A GO; Part 0 and every dry run read only; every write HOLDS for a go note): District of Columbia: one controlled scrape and load for the new vote keys, the B 26-0663 text re-extract and the recompute (OPEN-1761; scrapers #694, core #347). Broker Upgrades, 12-19

**Nothing in this note is a go.** No go is stated or quoted. Each write part needs Ramon's own words at prod naming **D.C.** and the part; the prod agent records them before acting. Part 0 and the dry runs read only and may be run once the image/core named below exist.

## What I need from you (in this order)
1. **Part 0 (read only):** prove the image and the core copy carry the fixes, take the baselines, record "now" as the restore point.
2. **Part 1 (the scrape; HOLDS for a go):** ONE D.C. scrape on the new image, no retry. This is the controlled load: it replaces every keyless D.C. vote with a keyed new row, once.
3. **Part 2 (read only, right after Part 1):** the counts below; then a second look (idempotence: nothing changes on the next D.C. run).
4. **Part 3 (the text re-extract; dry run read only, the save HOLDS for a go):** `refresh-extraction dc` on core d52937f2 or later.
5. **Part 4 (the recompute; dry run read only, the commit HOLDS for a go).**
6. **Part 5 (broker side; read only):** the Motion counts before and after (a stop rule: duplicates).
Then stop until I post `reply-verified-dc` (NOT A GO).

## Why (plain words)
D.C.'s votes have never had a stable key: the loader matched them by motion text, date and organization, so the stored votes cannot be told apart reliably (Data check: "vote keys"). Scrapers #694 gives every D.C. vote a key `dedupe_key = "26#<bill>-<action>-<result>"`, unique on all 1,975 stored votes (measured on the Mac copy of production). Separately, core #347 fixes D.C.'s text reader: numbered Introductions and Engrossments lost their **budget tables** (B 26-0663's Engrossment stored 1,907 words against 5,501 on the site; with the fix 5,215; the 12 final-law documents of the six checked bills extract byte-identical to before). Both are merged. Nothing changes in production until these steps run.

## The code (full shas; read from GitHub 12-19 22:30 UTC)
* **Scrapers #694** merged as `6adeae3744e734baecda6fac3082e9865aa1f8fe` (12-19 22:29 UTC). Scrapers main tip today `5384d4d993a7976272c70bb54e266279363f53e6` (carries #694, #695, #696, #697, #698).
* **Core #347** merged as `d52937f2ef85375a2f44ba66f46551479497ea00` (12-19 22:33 UTC). Core main tip today `6b96e0874aa0f2a36a526b11697a4294fccc3d78` (carries #347 and #348, #349, #350).
* **WHICH IMAGE / CORE:** Part 1 needs a **scrapers image that carries scrapers `6adeae37` or a later main commit** (the registered v229 is scrapers `3f266ce7`, core `d4e7c1ea`: it does NOT have #694; `ddp-scrapers:226`, `-db:153`, `-ca:116`). **v230 (or a later image) is HELD by the PM until Ramon decides which states may scrape and the core pin: this note does not name a tag; Ramon decides.** The load rule that makes the key work (a vote with a `dedupe_key` is matched by the key alone) is already in core `d4e7c1ea` (`importers/vote_events.py` line 49), so the image's core pin does not have to move for the keys; **for documents the image archives it should carry core `d52937f2` or later** (the budget-table fix). Parts 3 and 4 do **not** need an image: they run from a throwaway core copy.
* **Important sequencing fact:** ECS launches the latest active revision, so **the first D.C. run on the new image does the re-key by itself, whenever it runs** (the nightly/weekly cadence). The controlled trigger below is meant to be the first run on that image; if a scheduled D.C. run is due before Ramon's go, say so in your Part 0 answer and I will tell him.

## Part 0: gates and baselines (read only)
**Proof of the code (paste the lines):** the first `scraper image:` line of a D.C. task shows scrapers `6adeae37` or later and the revision numbers; `git rev-parse HEAD` of the throwaway core copy equals the full core sha you use (made with `git archive <sha> openstates` on `PYTHONPATH`; `openstates.__file__` points at the copy); `grep -c "dedupe_key" openstates/importers/vote_events.py` prints at least 1 (core); and for #347 `git log -1 --format=%H` of the copy is `d52937f2…` or a descendant (core main `6b96e087…` is one). Loader pin check with `--image-core <the image's core sha>`; on drift STOP and change nothing.
**Gates (before Part 1, again before each write part):** nothing in flight for D.C. (no scrape, archive, load or recompute; a second trigger answers 409); **no ddp-sync job in the last 12 minutes**; **not Sunday 02:00 to 04:30 UTC; not WA 02:30, USA 03:00, PA 04:00 and the hours after; not inside a weekly 12:00 slot's first hour; not 05:00 to 07:00 UTC.** Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time). Before Part 1: save the D.C. vote-event ids and keys, mode 600 (SQL below) with row count and md5: that is the way back for the ids.
**Baselines (production; mine, read on the Mac copy of production 12-19 23:05 UTC, are in the comments: compare and report both):**
```sql
-- D.C. session 26: votes, keyed votes, person votes, passage-labelled.
-- Mac: 1975 | 0 | 25127 | 574
select count(*), count(*) filter (where dedupe_key is not null and dedupe_key <> ''),
       (select count(*) from opencivicdata_personvote pv join opencivicdata_voteevent v2 on v2.id=pv.vote_event_id
          join opencivicdata_legislativesession l2 on l2.id=v2.legislative_session_id
          where l2.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government'),
       count(*) filter (where 'passage' = any(motion_classification))
from opencivicdata_voteevent ve join opencivicdata_legislativesession ls on ls.id=ve.legislative_session_id
where ls.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government';

-- bills and documents. Mac: bills 2080 | documents 4197 | errors 5 | with a comparison 2114
select (select count(*) from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government'),
       count(*), count(*) filter (where d.is_error), count(*) filter (where d.diff_from_previous_version is not null)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government';

-- B 26-0663's four documents (whitespace-split words; Mac: Engrossment 1720, Enrollment 3053, Introduction 2231, Signed Act 3219; all is_error false)
select d.version_note, d.is_error, array_length(regexp_split_to_array(trim(d.raw_text), '\s+'), 1)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id where b.identifier in ('B26-0663','B 26-0663') order by 1;

-- the id list to save (mode 600): all D.C. vote-event ids
select ve.id from opencivicdata_voteevent ve join opencivicdata_legislativesession ls on ls.id=ve.legislative_session_id
where ls.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government' order by 1;
```
(The Mac copy's word counts differ from the fork's compare counts, 1,907 -> 5,215, because it counted words differently; judge the change by the DELTA: the Engrossment gains about 3,300 words.)

## Part 1: the scrape (HOLDS for a go note naming D.C.)
ONE `POST /ddp-sync/v1/trigger/openstates-scrape/dc`: **no `sessions=` parameter** (the manifest says `session_arg: null`, `start_filter: false`: every D.C. run walks everything), no `full`, no retry. *Shape copied from the Michigan reload request `63c8d989` (`/openstates-scrape/<st>`) with its `?sessions=` removed per the D.C. manifest entry; I did not find a D.C. trigger on this branch, so confirm the path against ddp-sync's trigger docs.* Expected answer 202 with one entry; more than one = stop. Collection and load: the D.C. LIMS walk of about 2,080 bills; duration unknown on the new image (earlier D.C. runs: see your own notes); the archive follows, then LegBot hand-off for any new documents (LegBot holds the state's lock afterwards: do not start another D.C. run inside it).
**Stop rules:** any 403 or 429; a failed task; not exactly one entry; the first `scraper image:` line not carrying scrapers `6adeae37`+; a Traceback in the load; a D.C. vote count after the run more than 3 away from the baseline that is not explained by new votes since (report the number); a bill outside D.C. changing.

## Part 2: the controlled load (read only, right after the run closes)
```sql
-- run Part 0's first query again. EXPECTED: votes about 1975 (plus any new votes since) | keyed = ALL of them | person votes about 25127 | passage 574
-- and the proof that every D.C. vote now has a unique key and none of the old ids survive:
select count(*), count(distinct dedupe_key), count(*) filter (where dedupe_key like '26#%') from opencivicdata_voteevent ve join opencivicdata_legislativesession ls on ls.id=ve.legislative_session_id where ls.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government';
-- old ids still present (compare with the saved id list): EXPECTED 0
```
**Why the ids change (from core's load code, `vote_events.py` lines 29 to 53):** a vote with a `dedupe_key` is looked up by the key alone; no stored vote has one, so each is created as a new row and the bill's old keyless votes are deleted at the end of the load. **So the first load changes ALL 1,975 D.C. vote ids once**; the second load changes nothing. **Idempotence proof:** the next D.C. run (or a second controlled trigger only if Ramon says so) must read vote count and keyed count unchanged and `old ids present` still 0. If the Mac replica or api-v3 shows keyless D.C. votes after Part 1, report the counts and stop.

## Part 3: the B 26-0663 text re-extract (dry run read only; the save HOLDS for a go)
From a throwaway core copy at `d52937f2ef85375a2f44ba66f46551479497ea00` (or core main `6b96e087…`) on `PYTHONPATH` in the hand-run container (proof `git rev-parse HEAD`), `nice -n 19`, not 02:00 to 05:00 UTC, no ddp-sync recreate during it:
`os-text-extract refresh-extraction dc --doc-timeout 120 --progress-every 200` (dry run is the default; it prints one line `dc: [DRY RUN] bills_with_stale_docs=… stale_docs=… diffs_would_change=… docs_skipped=… docs_refused=… …`).
**Expected: at least 2 stale documents (B 26-0663's Introduction and Engrossment); `docs_refused=0`, `timeout_docs=0`, `timeout_bills=0`.** I could NOT measure the full count: the Mac copy has no D.C. archive bytes (my dry run there skipped all 4,197 documents with an S3 credentials error), so the number of other D.C. documents the new reader changes is unknown: **a count above 300 stale documents is a stop-and-report for a read, not a failure** (my guess, flagged as one; the fork's check was 12 final-law documents unchanged and 11 PDFs measured). The save (`--commit`): HOLDS for a go naming D.C. and the count the dry run printed; before it, a mode-600 backup of the D.C. document rows (id, bill id, note, date, source url, media type, raw text, error flag, hash, archive location, comparison and baseline ids) with row count and md5 (the Oklahoma/Delaware practice), plus the restore point. After the save: repeat the dry run (expect `stale_docs=0`).
The archive's stored original is not touched by a re-extract (it re-reads the saved bytes); the bucket is versioned with object lock anyway (your 12-19 22:40 reply).

## Part 4: the recompute (HOLDS for a go)
`os-text-extract recompute-diff-order dc --dry-run --list <lasting path>/dc-recompute-dry-<date>.csv` on the same core copy. **Expected (measured by me on the Mac copy today, core `6b96e087`, BEFORE any re-extract; text changes do not move the order flags): `dc: [DRY RUN] 2080 bills checked | unchanged=4197 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 0 documents.** Paste the exact lines and the list's md5. Anything other than 0 corrected is a stop-and-report (no commit on a guess); with 0 there is nothing to commit and the recompute is closed.

## Part 5: the broker side (read only; a STOP RULE)
The broker keeps its own copy of each vote as a **Motion**, found by the OpenStates vote id; **when a vote's id changes, the broker matches the stored Motion by the natural key (bill, chamber, date)** (ddp-broker-py `openstates_service.update_or_create_motion`, docstring and the `Motion` index): exactly one match with a different id: the id is recorded as a legacy id and the row's id is overwritten (the same Motion row, scorecard history kept). **My reading of the code, not run: if a bill has TWO D.C. Motions on the same date, the match is by the incoming id, then by motion text; two distinct real votes with near-identical text could be merged, and a vote that matches nothing is created as a NEW Motion beside the old one (a duplicate).** The Mac dev copy holds no D.C. Motions, so I could not test it. Baseline, read before Part 1 and again about one day after (the broker re-links a bill when it next syncs it; the timing is not derived here):
```sql
-- broker: D.C. Motions, scorecard-eligible ones, bills with a Motion, legacy ids, same-day pairs (the exposure)
select count(*), count(*) filter (where m.eligible_for_scorecard is true), count(distinct m.bill_id)
from common_motion m join common_bill b on b.id=m.bill_id join common_legislativesession s on s.id=b.session_id join common_jurisdiction j on j.id=s.jurisdiction_id where j.iso2='DC';
select count(*) from common_motionexternalid e join common_motion m on m.id=e.motion_id join common_bill b on b.id=m.bill_id join common_legislativesession s on s.id=b.session_id join common_jurisdiction j on j.id=s.jurisdiction_id where j.iso2='DC' and e.scheme='legacy_openstates';
select count(*) from (select m.bill_id, m.origin_chamber_id, m.date::date, count(*) from common_motion m join common_bill b on b.id=m.bill_id join common_legislativesession s on s.id=b.session_id join common_jurisdiction j on j.id=s.jurisdiction_id where j.iso2='DC' group by 1,2,3 having count(*)>1) t;
```
(These queries ran on the dev copy, which holds 0 D.C. Motions: shape only.) **Expected after the re-link: the Motion count unchanged (plus any new votes), eligible count unchanged, legacy ids about equal to the Motions that were re-keyed, and no D.C. scorecard number changing.** **STOP RULE: the D.C. Motion count RISING beyond new votes means duplicates: report the counts and stop; the repair is a broker-side merge (`_merge_duplicate_motions`), not yours.** If the same-day-pairs baseline is 0 the duplicate risk is small and says so.

## What I check on the Mac side afterwards
The replica's D.C. counts after the load and save (votes, keyed, person votes, passage 574, bills 2,080+, documents 4,197+); B 26-0663 Engrossment up by about 3,300 words and Introduction up; the six bills' 12 final-law documents unchanged (byte-identical text); the vote keys unique; no D.C. bill outside the run changed. Then `reply-verified-dc`.

## Not authorized
Any other state; the `--commit` of the re-extract or the recompute without its own go; a second D.C. scrape; a scorecard change; LegBot; Voatz; any restart or container change; moving ddp-sync's or api-v3's core pin.
## Rollback
Part 1: the old keyless votes are deleted by the load; the ids cannot be put back; the saved id list and vote rows (mode 600) are the record, the restore point is the way back (Ramon's own go). Part 3: the document-rows backup restores the text; the archive originals are never touched. Part 4: the change list restores the flags (0 here). Part 5: nothing to undo on the broker; duplicates are a broker-side merge.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
