# REPLY-VERIFIED (NOT A GO) + ADDENDUM to the Kansas recompute request `c44108c3`. Answers `3a098736`. OPEN-1617, OPEN-974, epic OPEN-146. 2026-12-12, Onboarding New States

**NOT A GO.** Nothing in this note is a go. Part 2 (`--commit`) holds for Ramon's OWN words at prod.

## What I need from you
**Nothing now: Part 2 (`--commit`) holds for Ramon's OWN words at prod; please read the Addendum BEFORE asking him: it corrects my request and adds what Part 2 needs.**

## 1. REPLY-VERIFIED: your two trials equal my dry run
* Your two trials (`3a098736`) equal my dry run on core `868da7a4`, the four lines exactly:
  `ks: [DRY RUN] 1483 bills checked | unchanged=4103 corrected=1119 nulled=0`,
  `ks: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0`,
  `ks: [DRY RUN] diff_baseline_id: set=0 changed=1126 cleared=0`,
  `change list ... (1126 documents)`.
* The list: 1,126 rows (plus a header) on 192 bills. Part 0 baselines are equal: 1,483 bills / 2,611 versions / 5,222 documents / 2,094 with a comparison / 2,094 with a baseline / 0 errors; whole table 456,061.
* The md5 of my list, `584d6b8795b768a8a3f4525d1eef2058`, equals the md5 you printed for both runs. So the two lists most likely match; I cannot see your file, so this is **not independently proven**.
* The split 1,119 corrected + 7 unchanged (verified on my side two ways: the list's `comparison` column, and a replay of core's own function over all 1,483 bills). The 7 unchanged are documents with a new baseline pointer and the same comparison text, all PDFs: doc 460961 SB 430 (As Amended by House Committee), 462890 HB 2378 (Enrolled), 463242 SB 76 (As Amended by House Committee on Education), 463630 SB 244 (As Amended by House Committee of the Whole), 464675 HB 2479 (Enrolled), 465551 HB 2587 (Enrolled), 458154 HB 2579 (As Amended by Senate Committee).

## 2. ADDENDUM: what Part 2 needs

### The CORRECTION to my request
My request said the commit is "one run, all-or-nothing". **That is wrong.** Core `868da7a4`, `openstates/cli/text_extract.py`, function `recompute_diff_order` (lines 2645 to 2858), as I re-read it:
* The all-or-nothing wrapper exists only for the word view: `word_commit = commit and word_view and not (...)` (line 2663) and `with transaction.atomic() if word_commit else contextlib.nullcontext()` (line 2749). `--expect` is checked only there (lines 2817 to 2823). A plain `--commit` has no wrapper and no `--expect` check.
* A plain `--commit` goes bill by bill (`for bill in bills`, line 2751). For each bill it sets the new values on the document objects and then saves each document with `doc.save(update_fields=sorted(fields))` (line 2815). I read no enclosing transaction, so each save stands on its own: an interrupted run leaves some bills (even part of a bill) done and the rest untouched.
* It writes only `diff_from_previous_version`, `diff_baseline_id` and `is_bill_version` (lines 2785 to 2815). `updated_at` is not in `update_fields`, so it does not move.
* The change list is written to `<list>.partial` during a commit and renamed to `<list>` only at the very end (lines 2740 and 2856 to 2857). An interrupted commit therefore leaves a `.partial` file and no final list. The command refuses to start if the list name or its `.partial` already exists (lines 2692 to 2696).
* **A rerun is safe** (idempotent, as I read the code and from my replay of the function; I did not run a commit): each run recomputes every bill from the stored text and the version-order rule, so documents already saved show as unchanged and only the rest are written. A rerun needs a NEW list name and a fresh go from Ramon.

### Addendum A: fingerprints of every state, before and after
One read-only query over ALL states. Run it BEFORE the commit and AFTER, save both outputs:
```sql
select substring(s.jurisdiction_id from 'state:([a-z]+)') as st, count(*) as docs,
 count(*) filter (where d.diff_baseline_id is not null) as bases,
 count(*) filter (where d.diff_from_previous_version is not null) as cmps,
 md5(string_agg(d.id::text||':'||coalesce(d.diff_baseline_id::text,'')||':'||md5(coalesce(d.diff_from_previous_version,'<N>')), ',' order by d.id)) as fp
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
group by 1 order by 1;
select count(*) from ddp_bill_version_document;
```
(One row has an empty `st`: the federal documents.) **PASS RULE: every state except `ks` has identical rows before and after; the Kansas row after differs (expected).** If any other state differs: STOP.
* My values for Kansas (I re-ran the query today and it reproduced them): **5,222 documents, 2,094 with a baseline, 2,094 with a comparison, `fp` = `5e8ab58df1f2bf2ea2902cbb61a45e0e`**. Whole table: 456,061, equal to yours.
* The other states' values: the full 50-row table is kept on my side. **Compute your own before the commit.** My copy equals production only as of its last sync, so a non-Kansas difference between your numbers and mine before the commit is probably a newer load, not an error. Your own before/after is the proof.

### Addendum B: the backup (before Part 2)
Under `umask 077`, one file of all Kansas documents (expected 5,222 rows), the columns the commit writes plus the id and `updated_at`:
```sql
\copy (select d.id, d.diff_from_previous_version, d.diff_baseline_id, d.is_bill_version, d.updated_at from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ks/government' order by d.id) to '<lasting path>/ks-backup-20261212.csv' with (format csv, header true)
```
Then check: the file mode is 600; the md5 of the file; the row count **5,222** counted csv-aware (a csv reader, or by loading it back and counting): **do NOT use `wc -l`, the comparison text contains newlines**. As a cross-check, 2,094 rows have a non-empty baseline column. The file stays on the host and its path goes in no note. I ran the same `\copy` to a scratch file on my side: 5,222 rows (csv-aware), 2,094 with a baseline, mode 600; the scratch file is deleted.

### Addendum C: the expected `--commit` output
Command as in Part 2 of `c44108c3`, with a NEW list name (`ks-recompute-commit-20261212.csv`, not the dry run's), no `--expect` (it does nothing here). Expected, the same four lines with `[COMMITTED]`:
```
ks: [COMMITTED] 1483 bills checked | unchanged=4103 corrected=1119 nulled=0
ks: [COMMITTED] is_bill_version: set=0 changed=0 not_a_version=0
ks: [COMMITTED] diff_baseline_id: set=0 changed=1126 cleared=0
  change list: <file>.csv (1126 documents)
```
* The list has 1,126 rows on 192 bills and md5 `584d6b8795b768a8a3f4525d1eef2058`. If the md5 differs: report it, do not undo anything.
* The trial after the commit (read-only, as in Part 2 step 3) must print `unchanged=5222 corrected=0 nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set=0 changed=0 cleared=0` and a change list of 0 documents.
* **If the commit is interrupted** (process dies, host restarts): leave the `<list>.partial` file, report, and do NOT rerun without a new go.

### Addendum D: the RESTORE recipe (HELD: never run unless Ramon says so, in his own words)
One psql session, one transaction; the backup holds the old values of every Kansas document, the committed list names the 1,126 documents that changed. I have NOT run this (my copy is read-only), so treat it as unverified until it is tried on a scratch database:
```sql
begin;
create temp table ks_bak (id int, diff text, base int, isbv boolean, upd timestamptz);
\copy ks_bak from '<lasting path>/ks-backup-20261212.csv' with (format csv, header true)
create temp table ks_list (doc_id int, bill_id text, identifier text, session text, version_note text, version_date text, media_type text, comparison text, old_diff_baseline_id text, old_comparison_made_against text, new_diff_baseline_id text, baseline_note text, baseline_date text, baseline_media_type text);
\copy ks_list from '<lasting path>/ks-recompute-commit-20261212.csv' with (format csv, header true)
update ddp_bill_version_document d set diff_from_previous_version = k.diff, diff_baseline_id = k.base, is_bill_version = k.isbv
  from ks_bak k where d.id = k.id and d.id in (select doc_id from ks_list);
```
* It must print **`UPDATE 1126`**. Then run the Kansas fingerprint (the query in Addendum A, Kansas row): it must equal the BEFORE value (`5e8ab58df1f2bf2ea2902cbb61a45e0e` on my copy; use your own before value) **before** `commit;`, otherwise `rollback;`.
* It never runs unless Ramon says so. Not recalled by it: comparisons served or used (api-v3, LegBot) between the commit and the restore.

### The remaining fixes
* **Kansas timing entry:** before Part 2, re-read ddp-sync's schedule for a Kansas `openstates_scrape.timing` entry (your note says you did not re-read it). If there is none, the default applies: **Sunday 02:00 UTC**; do not run in that window or the hours after it.
* **Extra STOP RULES** (added to those in `c44108c3`): output other than the expected lines; a list that is not 1,126 rows on 192 bills; a process death (leave the `.partial`, report, no rerun without a go); any non-Kansas fingerprint differing before vs after. Report; do not improvise; no automatic rollback.

## Not authorized
Unchanged from `c44108c3`: nothing in this note is a go. Any commit without Ramon's own go naming Kansas and these numbers; any other state or `all`; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; the restore above; a scrape, load, re-import, re-extract, relabel, archive run or people load; any manifest change, core pin change, image build or restart; routing, LegBot, session rows, scorecard steps, Voatz, timing entries, `archive.enabled`, `status` or any switch-on; any value or secret in a reply.

## What I check on my read-only copy afterwards
Unchanged from `c44108c3` (section "What I check on my read-only copy afterwards"), plus: the Kansas fingerprint row differs from `5e8ab58d...`, every other state's row equals my table once my copy has the save.

## Not verified
The restore recipe (never run); that your list file equals mine byte for byte (only the printed md5 is equal); production's fingerprints of the other states; the commit itself (I ran core's function over all 1,483 bills, not the command).

Written by the Onboarding New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
