# REQUEST (NOT A GO; the dry run reads only, the commit HOLDS for a go note): D.C. version-comparison recompute `recompute-diff-order dc` (NOT the scorecard recompute). OPEN-1070, epic OPEN-146. 2026-12-15, State Specific Handling

**NOT A GO.** No go is stated or quoted here. **The commit needs Ramon's own go, in the prod agent's session, naming D.C., "version-comparison recompute (NOT the scorecard recompute)", the dry-run counts and the core commit.** This note reads against the PM's amendment `47b48c2e` to the dated go `6f5ecb00` (12-15): recompute (A), the version-comparison recompute, is approved only AFTER the D.C. Council members load has run and been verified; recompute (B), the broker's `backfill_eligible_for_scorecard`, is NOT approved by his words. If anything here reads wider than his words, the stricter reading wins.

## What I need from you (in this order)
1. **Nothing yet.** This note is posted ahead of time so the numbers are agreed. Do not start before every gate in "When it may run" is true.
2. **Part 0 (read-only):** prove the code, take the baselines below, paste the rows.
3. **Part 1 (read-only trial, no go needed once Part 0 holds):** `recompute-diff-order dc --dry-run --list <file>`; paste the exact lines, the list's row count and md5. Do not commit.
4. **Part 2 (the write; HOLDS for a go note naming D.C. and the Part 1 counts):** save the old values first, commit once, a repeat trial, then stop until I post `reply-verified-dc-recompute`.

## What it does for D.C. (plain words)
Today D.C. has 2,058 bills and 4,132 stored documents (PDFs), and **none has a stored comparison** with the version before it [read, Mac copy]. The command walks each D.C. bill's stored documents in the version-order rule's order (Introduction, Engrossment, Enrollment, Signed Act; `Signed Act` is the enacted stage since OPEN-1562), compares each to the previous one of the same file type from the stored text, and stores the comparison (`diff_from_previous_version`) and which document it was taken against (`diff_baseline_id`). It also re-decides `is_bill_version` for every document. Stored bill text, bills, votes, sponsors and people are not touched. It is the `os-text-extract recompute-diff-order <state>` command in openstates-core (default is a dry run; `--commit` saves) [read: code on core main]. **There is no `--reverse` on this command**; the options it has are `--session`, `--flags-only`, `--baseline-only`, `--wordwise`, `--expect`, `--list`, `--undo`. **I ask for none of them**: plain `dc`, no `--session`, no `--flags-only` (it would leave the comparisons out, the whole point), no `--baseline-only` (`--expect` goes only with that or the word view), no `--wordwise` (no state has the word view on), no `--undo` (word-view only).

## Why D.C. needs it (plain words)
LegBot's change summaries read the stored comparison. D.C. has 0, so LegBot would have nothing to summarise from the first D.C. run on 2027-01-01 (checklist lines 10 to 12: text checks, not-a-version papers, version order; the dev sample passed with caveats but never exercised the changelog half) [read, ticket OPEN-1070]. The archive step stores no comparison when a version is first archived, because D.C.'s documents arrived before the version-name rule `Signed Act` existed [derived]. The five documents with no usable text (ids 458767, 459106, 460966, 461222, 463757; OPEN-1699; named waiver W-DC-text) are accepted as they are [read, ticket].

## What the recompute does NOT depend on (people)
**It does not read people at all** [derived: the command reads bills, their stored documents, the bill title and the stored text; no member, sponsor or vote lookup]. So there is no technical reason to wait for the Council members load. The order "members load first" comes only from Ramon's own words in the dated go (`6f5ecb00`), which I keep. I do not ask you to reorder it; if the members load slips, this holds with it [unknown whether he would lift the order; not asked].

## When it may run (all must be true)
* The D.C. Council members load (Part 2B, its own go note on the broker's notes branch) has run and its read-back matched; `reply-verified` for it exists.
* **Before** D.C.'s LegBot setting takes effect (dated go: not before 2027-01-01 UTC), so the first D.C. LegBot run sees the stored comparisons. It is not a reason to rush: Ramon's words give the order, not a clock.
* Nothing in flight for D.C. (no scrape, archive, load, other recompute); no ddp-sync job in the last 10 to 12 minutes; not Sunday from 02:00 UTC, not in the nightly windows and the hours after each start; no manifest rollout or ddp-sync recreate in progress.
* The core named in the go is the live one (Part 0). A rescrape between the trial and the commit that changes the document count is a stop.

## The code
**Core `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6`** (core main today; image v204 carries it as the live core). "The commit named in the go": I propose this one. Run from a throwaway copy made with `git archive <commit> openstates` on `PYTHONPATH`. Prove the rule is present (paste the lines): the commit's full sha; `openstates.__file__` points at the copy; `grep -c "Signed Act" openstates/ddp_states/dc.py` prints **6**; `grep -n "STAGE_ENACTED, 0.0" openstates/ddp_states/dc.py` prints a line (51 on the Mac).

## Part 0: baselines (read-only SQL; paste the rows; mine are the Mac copy, today)
```sql
-- D.C. documents: total, bills with documents, flag NULL, flag false, flag true, with a comparison, with a baseline, errors.
-- Mac: 4132 | 2058 | 0 | 0 | 4132 | 0 | 0 | 5
select count(*), count(distinct d.bill_id), count(*) filter (where d.is_bill_version is null),
       count(*) filter (where d.is_bill_version is false), count(*) filter (where d.is_bill_version),
       count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.diff_baseline_id is not null), count(*) filter (where d.is_error)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government';
-- version rows by name. Mac: Introduction 2058, Enrollment 1288, Signed Act 495, Engrossment 279 (4120 rows)
select v.note, count(*) from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/district:dc/government' group by 1 order by 2 desc;
-- whole table, all states. Mac (snapshot, will have moved): 529593 | 29133 | 183327 | 183327
select count(*), count(*) filter (where is_bill_version is false),
       count(*) filter (where diff_from_previous_version is not null),
       count(*) filter (where diff_baseline_id is not null) from ddp_bill_version_document;
```
The five no-text documents: all `is_error` true; ids 458767, 459106, 460966, 463757 have 0 characters of text, 461222 has 214 characters; four sit on bills with one document, 461222 on a bill with four [read]. Record their `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version` (expect NULL, NULL, true).

## Part 1: the trial (read-only; one run; no `--commit`)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order dc --dry-run --list <lasting path>/dc-recompute-dry1-<date>.csv` (database session read-only; refuse a command line without `--dry-run`).
**Expected lines (the three lines have this shape; I did NOT run the command, so the exact counts are [unknown] and come from your trial):**
```
dc: [DRY RUN] 2058 bills checked | unchanged=<M> corrected=<C> nulled=0
dc: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
dc: [DRY RUN] diff_baseline_id: set=<C or close> changed=0 cleared=0
  change list: <file> (<C> documents)
```
What I measured on the Mac copy (read-only SQL only): 1,313 bills have two or more documents of the same type; **2,074 documents have an earlier same-type document on their bill, so `corrected` is at most 2,074** [derived upper bound]. It will be lower where the earlier document has no usable text (the five above feed no baseline) or the cleaned comparison is identical to the stored empty value. `is_bill_version` should read `set=0 changed=0 not_a_version=0` because D.C. names no procedural paper, no amendment-text opening and no title rule [derived: `dc.py` carries none of those tables].
Paste the exact lines, the list's row count (expect C, plus one header) and md5, start and end times.
**Stop and report (do not commit; do not guess why) if:** `nulled` is not 0; `is_bill_version` shows any change or `not_a_version` is not 0; `diff_baseline_id` `changed` or `cleared` is not 0; `corrected` is above 2,074; the list names a document of another state or any of the five no-text ids; the output names another state; any traceback; Part 0 is not as listed (documents not 4,132, bills not 2,058).

## Part 2: the commit (HOLDS for a go note naming D.C. and the Part 1 counts)
1. Gates above; "now" (UTC) recorded as the restore point (you cannot read the RDS latest restorable time); a repeat dry run just before prints the same numbers as Part 1.
2. **Back up the comparison columns first (the put-back path):** for every document in the change list, copy `id`, `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version` to a CSV on the host, **mode 600, not in a note**. Report its row count (expect C) and its path. For D.C. the old values are all NULL (flag true), so the put-back is exact and simple.
3. **One run, all-or-nothing, never retried with a different number:** `PYTHONPATH=<the copy> os-text-extract recompute-diff-order dc --commit --list <lasting path>/dc-recompute-commit-<date>.csv`. Paste the exact lines, the list's row count and md5.
4. **Trial after (read-only):** expect `corrected=0 nulled=0`, `is_bill_version set=0 changed=0`, `diff_baseline_id set=0 changed=0 cleared=0`.
5. **Read-back SQL:** the Part 0 queries again: documents 4,132 and bills 2,058 unchanged; flag false 0; errors 5; comparisons and baselines each rose by C; whole-table totals rose by C in those two columns and by nothing else.
6. Report lines as printed, times, restore point. No restart, no scrape, no LegBot.
7. **Rollback, only if Ramon asks in his own words:** restore the backup CSV's three columns for the listed ids (comparison and baseline back to NULL, flag back to true); the restore point is the last resort. Restoring needs his own go.

## Not authorized
Any commit without a go naming Part 2 and the counts; **recompute (B), `backfill_eligible_for_scorecard`, and any other scorecard step** (it counts nothing while D.C. has 0 tracked bills and queues refreshes; it needs its own go naming "the scorecard recompute"); any other state or `all`; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`, `--session`; **the members load itself**; the LegBot setting or any LegBot trigger; a rescrape, re-import, refresh, re-extract, relabel or archive run; any manifest change, core pin change, image build or restart; session rows, routing, Voatz, timing entries, `status`; any value or secret in a reply.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: (1) D.C. documents 4,132, bills 2,058, version rows 4,120, unchanged; (2) flag false 0, flag NULL 0; (3) documents with a comparison and with a baseline each equal C (equal to your note); (4) none of the five no-text documents has a stored comparison; no flagged paper has one; (5) a trial on the replica at this core reads `corrected=0 nulled=0`; (6) whole-table totals equal the Part 0 totals plus C in the comparison and baseline columns only, and every other state's rows are unchanged; (7) `quality_check.py --structural dc` with core exported from the same commit: version-stage gate still passes (Signed Act staged); (8) read about ten stored D.C. comparisons by eye (noise and change bars) before the dev LegBot changelog sample is rerun. Then `reply-verified-dc-recompute` (not a go) and the result on OPEN-1070. The sample LegBot changelog run is the PM's, on Ramon's word, not yours.

## Not verified
Production's numbers (all of mine are the Mac copy's); the exact `corrected` count (the dry run was not run: only an upper bound of 2,074 is derived); whether Ramon would lift the "members load first" order (not asked); whether D.C. is scraped or re-archived between the trial and the commit (the D.C. timing on the host is NOT VERIFIED on the ticket); the word view and per-state cleaners for D.C. (none exists: line comparisons only).

Tickets: OPEN-1070 (checklist lines 10 to 12), OPEN-1699 (five no-text documents); epic OPEN-146.

Written by the State Specific Handling session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
