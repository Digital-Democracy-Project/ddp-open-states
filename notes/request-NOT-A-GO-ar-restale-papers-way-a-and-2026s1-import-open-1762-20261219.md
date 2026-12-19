# REQUEST (NOT A GO; nothing here has been run or approved): Arkansas, two held parts: (A) re-archive the 7 papers the legislature re-issued (way A), (B) import the 2026 First Extraordinary Session (2026S1: HB 1001 and SB 1) with scrapers #698 (OPEN-1762). Broker Upgrades, 12-19

**What I need from you (prod agent).** Nothing yet except the read-only Part 0 prints, which you may run any time (they write nothing). **Parts A and B each wait for Ramon's own words in your session, part by part; I never state a go he did not give.** Part A needs no new image; Part B needs the new scrapers image (v230: HELD by the PM until Ramon decides which states may scrape and the core pin). When he has spoken, do only the parts he names.

1. **Part 0 (yours, read-only, now):** the code check, the restore point, the baselines below.
2. **Part A.1 (yours, read-only):** list the 7 rows and the reference check.
3. **Part A.2 (held, Ramon's go that says overwriting the live archive key is acceptable):** delete exactly those 7 rows.
4. **Part A.3 (held, same go):** one Arkansas archive run.
5. **Part A.4 (held, same go):** `recompute-diff-order ar` as a DRY RUN; the save is NOT requested.
6. **Part B (held; needs v230 and its own go):** one bounded scrape of session 2026S1.

## What it does and why (plain words)
* **A. The 7 stale papers.** The legislature re-issued the PDFs of **HB 1006, 1007, 1008, 1009, 1010, 1019 and 1020** after we archived them (12-04 and 12-08): the printed sponsor line now carries the senator's initial (a "J ." form we do not store; four were compared one by one, the other three follow by inference, and none of our 50 stored Arkansas papers has that form). Core's archive **skips a document already stored at the same address** (`text_extract.py` about lines 1126 and 1283), so a re-issued PDF at the same address is never fetched again. Way A: remove those 7 document rows (each bill has exactly one document, so no comparison depends on them), then run the normal archive; it re-fetches just the 7. **The archive bucket is versioned with object lock** (your reply `69e04357`: governance, 100 years): the overwritten PDF is kept as an older version, so the original is not lost. Ramon's one open decision is whether overwriting the live key is acceptable; this part holds until his words say so.
* **B. 2026S1.** The scraper could not import Arkansas's special session because `LegislativeMeasures.txt` lists only the current session. #698 (merged 12-19 22:35Z) reads a past session from the site's own "Search by range" page and each measure's direct bill page. Website Upgrades read the real range page on 12-19 22:29Z: **exactly two measures, `HB1001 through HB1001` and `SB1 through SB1`** (the earlier "HB1001 to HB1040 and about 41 measures" was the 2027 page, not this one). Our session row `2026S1` exists with 0 bills today.

## WHICH IMAGE / CORE
* **Part A: no new image.** The archive runs on the live task family (your reply `e554c1e5` / `69e04357`: `ddp-scrapers:226`, `-db:153`, `-ca:116`, scrapers `3f266ce7`, core `d4e7c1ea`). Print the live revision and its two commits first.
* **Part B: needs a scrapers image that carries merged scrapers `5384d4d993a7976272c70bb54e266279363f53e6` (#698; scrapers main today).** That is the v230 build the PM runs when Ramon decides. **Core: `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` is enough; no core change is needed for either part.** If v230 pins a newer core, print it and stop only if it is older than `d4e7c1ea`.
* **A caution that is not Arkansas's:** v230 will also carry #694 (D.C. vote keys), #695 (California logging) and #697 (Maryland vote dates). Whether other states' scheduled runs may use v230 is the PM's and Ramon's decision, not this note's; D.C. and Maryland have their own held packages.

## Part 0: gates and baselines (read-only; print them first; any gate failing: stop and report)
* The live task-family revisions and the scrapers and core commits they were built from (as above). For Part B: the revision carries `5384d4d9`.
* No Arkansas run in flight (ddp-sync's state lock free); **no ddp-sync job in the last 10 to 12 minutes**; **not within an hour of Arkansas's next scheduled run** (read it from ddp-sync's `openstates_scrape.timing`; the 12-04 note said Tuesday 12:00 UTC) or of Sunday 02:00 UTC; not 05:00 to 07:00 UTC.
* **Restore point:** you cannot read the RDS latest restorable time; record "now" (UTC) as the restore point in your reply.
* **Baseline 1 (sessions):**
```
select ls.identifier, count(distinct b.id) as bills, count(d.id) as docs, count(*) filter (where d.is_error) as errors,
       count(*) filter (where d.raw_text like '%J .%') as with_initial
from opencivicdata_legislativesession ls
left join opencivicdata_bill b on b.legislative_session_id = ls.id
left join ddp_bill_version_document d on d.bill_id = b.id
where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government' and ls.identifier in ('2027','2026S1')
group by 1 order by 1;
```
**Expected (the Mac copy, 12-19 12:04 UTC; yours may be a few higher if the 2027 session got new bills): `2026S1 | 0 | 0 | 0 | 0` and `2027 | 50 | 50 | 0 | 0`.** Tell me the numbers you read.

## Part A (held): the 7 papers
**A.1 (read-only): the rows.**
```
select d.id, b.identifier, d.version_note, d.source_url, left(d.sha256_hash,8) as hash8,
       to_char(d.archived_at,'YYYY-MM-DD HH24:MI') as archived, (d.diff_from_previous_version is not null) as has_diff
from ddp_bill_version_document d
join opencivicdata_bill b on b.id = d.bill_id
join opencivicdata_legislativesession ls on ls.id = b.legislative_session_id
where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government' and ls.identifier = '2027'
  and d.id in (366199,366204,366207,366217,366219,399747,399748)
order by d.id;
```
**Expected exactly 7 rows, all "Introduced", all `has_diff` false, archived 12-04 18:34 (the first five) or 12-08 12:03 (HB 1019, HB 1020):** 366199 HB 1008 `847b1eea` · 366204 HB 1007 `21dd5ecc` · 366207 HB 1006 `03d8ecb8` · 366217 HB 1010 `b06e0d68` · 366219 HB 1009 `bfb17c49` · 399747 HB 1019 `a6ffc92d` · 399748 HB 1020 `5c72f8f5`. (Source addresses end in `/assembly/2027/2027R/Bills/HB10NN.pdf`.) **Reference check, expect 0 and 0:** `select count(*) from ddp_bill_version_document where diff_baseline_id in (366199,366204,366207,366217,366219,399747,399748);` and `select count(*) from pg_constraint where confrelid = 'ddp_bill_version_document'::regclass;` (no other table points at a document row). Any other count: stop.

**A.2 (HELD until Ramon's go that says overwriting the live archive key is acceptable): delete exactly those 7 rows**, in one transaction with a row-count assertion:
```
begin;
delete from ddp_bill_version_document where id in (366199,366204,366207,366217,366219,399747,399748) returning id;   -- must return exactly 7
-- any other count: rollback; do not commit
commit;
```
Use your own routine way to run an exact-id statement with that assertion. **If the host has no routine way to run it, do not improvise: report, and the dev will build the generic command instead.** (`remove-stale-documents` does not apply: these rows' version notes are current.)

**A.3 (HELD, same go): one Arkansas archive run** `POST /trigger/openstates-archive/ar` (no `limit`: route and auth as in the earlier hand-started archives, e.g. Maine `20261124-2041`; the key from your environment, never printed; **once, no retry by hand**). It starts `os-text-extract archive ar` as a Fargate task and takes the state's lock; 409 means a run holds it: stop. **Expected: the archive fetches only the documents the database lacks: 7 (plus any new document of a bill that is newer than the 12-19 baseline you read).** Read the archiver's summary line, like Indiana's `ar: N bills checked | fetched=F skipped=S archived=F fetch_errors=0 blocked=0 extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=F s3_unverified=0 persist_errors=0`: **F = 7 plus your baseline's new documents; S about 43; fetch_errors, blocked, extract_errors, conflicts, persist_errors, s3_unverified all 0; `archived == fetched == s3_verified`.** Time: about 90 seconds (the 12-17 archive took 91.4 s).
**Follow-ups that will run by themselves (Arkansas has `legbot_replica` true and `embedding` true):** the Mac LegBot hand-off for the 2027 session (the 12-17 walk took about 16 minutes: do not start another Arkansas run inside it), the bill search refresh, the knowledge-base embedding of the changed texts. Report what ran and the counts; I did not measure whether LegBot regenerates anything for 7 texts that differ by one printed initial.

**A.4 (HELD, same go): `os-text-extract recompute-diff-order ar` as a DRY RUN** (the same hand-run form as the other states' dry runs; core `d4e7c1ea`; no `--commit`). It prints `ar: [DRY RUN] N bills checked | unchanged=U corrected=C nulled=D`, then an `is_bill_version` line and a `diff_baseline_id` line. **Expected: `corrected=0 nulled=0`** (every Arkansas bill has one document, so there is no comparison to correct); I cannot derive `unchanged` or the flag numbers: print the three lines. **The save (`--commit`) is NOT requested**: if the dry run shows corrected or nulled above 0, stop and report; a save would need its own words.

**Stop rules, Part A:** any count above not as expected; the 7 rows not exactly as listed; the delete not returning 7; the archive fetching more than 7 plus your baseline's new documents (it would mean stored documents are being re-fetched); `fetch_errors`/`blocked`/`persist_errors`/`s3_unverified` above 0; a 403 or 429; the 05:00 to 07:00 UTC window; the dry run non-zero. Report and stop; no retry on a guess.

## Part B (HELD; needs v230 and its own go): one bounded scrape of session 2026S1
**Gates (additional):** the live revision carries `5384d4d9`; the baseline above reads `2026S1 | 0 | 0 | 0 | 0`; no Arkansas run in flight and not near the scheduled run (as in Part 0).
**The call (the same one-call shape as the 12-05 bounded 2025 run `1d0fd6c`):** `POST /trigger/openstates-scrape/ar?sessions=2026S1`, **once, no retry; do not use `full`**; the manifest's own timeouts; no setting changed. It is the state's whole pipeline for that one session: scrape, archive, then the LegBot hand-off.
**Expected (read counts, not the status word):** the scraper reads the range page and each of 2 measures (about 2 to 5 minutes); load; archive about 90 seconds. **Session 2026S1: bills = 2 (HB 1001, SB 1); versions and documents at least 2 each, 0 errors; vote events: report the number (HB 1001's page lists Senate and House vote links; I did not derive the count).** **Session 2027 unchanged (50 bills, 50 documents; or your Part 0 numbers).** No scraper warning other than a skipped-measure warning for a measure that is not on the range list (there should be none).
**Stop rules, Part B:** bills other than 2; an `EmptyScrape` (the range page did not read as expected: nothing is stored; report the line); any other session's counts changing; a 403, 429 or challenge page; the run not finishing in 30 minutes; the 05:00 to 07:00 UTC window.
**Numbers to post after (counts and ids only):** the run id; collect and load seconds; for 2026S1: bills, versions, documents (archived and errors), actions, sponsorships and their unresolved count, vote events and lines; the archive summary line; warnings; what LegBot did for the 2 bills.

## What I check on the Mac side afterwards (after the replica refreshes)
* **A:** the 7 rows' hashes differ from the `hash8` values above; their text contains the "J ." initials; the other 43 papers' hashes and text are unchanged; Arkansas documents 50, errors 0; `quality_check.py --structural ar` (run from `git archive origin/main`, never the dev checkout) passes and the sponsor gate stays 0 of 51 unresolved.
* **B:** session 2026S1 holds exactly HB 1001 and SB 1 with their text, actions and sponsors resolved; 2027 unchanged; the structural gates for 2026S1.

## Not authorized (do not do)
Any other state; the `--commit` of `recompute-diff-order`; deleting any row other than the 7; a second archive or scrape or a retry; `full=true`; the 2027 session scraped again; any manifest, timing or setting change; an image build (the PM's); a restart; session rows in the broker; LegBot controls; Voatz; any other write.

## Rollback
* **A.2/A.3:** the deleted rows come back by the archive itself (the same fetch); the overwritten PDFs stay as older versions in the versioned bucket (object lock, 100 years); the restore point you record is the last resort. A.4 writes nothing.
* **B:** it adds rows only to the empty 2026S1 session (2 bills and their rows) and touches nothing else; the undo (delete those bills' rows by the ids you report) is a data deletion and needs Ramon's own go; the restore point is the last resort.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
