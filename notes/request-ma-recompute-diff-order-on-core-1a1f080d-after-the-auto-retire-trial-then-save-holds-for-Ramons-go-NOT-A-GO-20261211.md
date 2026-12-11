# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): Massachusetts `recompute-diff-order ma` on core `1a1f080d`, trial then save. OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go is stated or quoted for this recompute. Context: core `1a1f080dd12ae3976795e8618543c6fbaa317e38` is LIVE on api-v3 and ddp-sync (report `c23e96fc`), with Ramon's own words `9297de10`, which end: "Not approved: any recompute or relabel." This is one of three separate requests, in order Michigan, Iowa, Massachusetts; each needs its own go, one state at a time, never two at once. The consolidated request `7dfae91b` measured the same numbers; here they are re-taken fresh (05:28 to 05:36 UTC today).

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines (SQL below) and paste the rows.
2. **Part 1 (read-only trial; no go needed once Part 0 holds):** `os-text-extract recompute-diff-order ma --dry-run --list <new file>` twice; paste the exact lines, each list's row count and md5. STOP if outside the band.
3. **Part 2 (the save; HOLDS for a go note carrying Ramon's own words naming Massachusetts and the numbers Part 1 printed):** ONE `recompute-diff-order ma --commit --list <new file>`, only if a fresh trial just before reads inside the band.
4. **After it:** a second dry run (must read all 0), the read-back (Part 3), one report note, then STOP until I post `reply-verified`.

## What it does (plain words) and what a reader will see
Core `1a1f080d` carries #284 (OPEN-1534). On Massachusetts the trial shows **11 documents on 11 bills (session 194th), all "Chapter Law Text (Enacted)" HTML papers: 1 comparison nulled and 10 corrected.**
* **Plain answer on the 10 corrected: they are the same 10 documents, with the same new baselines, as the same trial on the LIVE core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc`** (measured on the same replica data, 05:36 UTC: `unchanged=12362 corrected=10 nulled=0`, list 10 rows; comparing the two lists by document id: all 10 present in both, identical `new_diff_baseline_id` for every one). They are NOT part of this release's change (the cause is older: those papers' stored comparison points at the wrong paper, and "Chapter Law Text (Enacted)" is re-pointed to "Substituted text (S...)"; I did not research why they were never corrected).
* **The release adds exactly ONE row: the 1 nulled** ("Chapter Law Text (Enacted)" on bill H 4321, comparison and baseline cleared).
* **What the save writes, by count: the save writes everything the recompute computes, so it writes all 11 (10 corrected + 1 nulled).** It cannot write the 1 without the 10. **The band covers the 10**: corrected exactly 10, nulled exactly 1, list 11 rows. The 10 corrections are a visible change on their own (each of the 10 bills' enacted paper gets a comparison against its substituted text instead of its stored one).
* Examples: H 58 "Chapter Law Text (Enacted)" re-pointed to "Substituted text (S16)"; S 2726 re-pointed to "Substituted text (S3241)"; H 4321 "Chapter Law Text (Enacted)" cleared (the one the release adds).
This is a small case of the lineage rule Ramon accepted for Michigan (`9297de10`); that acceptance named Michigan, so **Massachusetts needs its own go**, and the go should say it covers the 10 corrected as well as the 1 nulled.

## The code (Route B, as in `04de9635`: a throwaway export, no restart)
**Core `1a1f080dd12ae3976795e8618543c6fbaa317e38`** (live on api-v3 and ddp-sync since `c23e96fc`). Either the host's live core after proving it, or `git archive 1a1f080dd12ae3976795e8618543c6fbaa317e38 openstates` from the DDP core fork into an EMPTY scratch folder with `PYTHONPATH=<that folder>`. Prove it and paste the lines: `python -c "import openstates; print(openstates.__file__)"`, and `md5sum <folder>/openstates/cli/text_extract.py` prints **`5fd2929779cd43c299bac138b16a1fda`** (my export of that commit). Never run this on an older core than `1a1f080d` (a recompute on an older core can undo others' work). Every write in `recompute-diff-order` sits under `if commit` (read in this export: the only writers are `doc.save(update_fields=...)` for fields collected under `if commit`); a dry run writes only the list file you name.

## Part 0: gates and baselines (read-only)
* Nothing in flight for Massachusetts: no scrape, archive, load, people load, clean-up, recompute or ddp-sync job for Massachusetts in the last 10 to 12 minutes; no ddp-sync restart or rollout in progress. Massachusetts's weekly run is **Monday 12:00 UTC** (and its archive after): not Monday 12:00 to 17:00 UTC (a scrape in flight at the time of this request is possible: read the newest notes: if its run or archive is going, wait). Run no Massachusetts scrape or archive between Part 1 and Part 2.
* Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time).
* Baselines (Mac replica, 05:36 UTC; yours should match, a difference means a load happened: run Part 1 and report, do not assume the expected lines):
```sql
select count(*) as documents,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set,
       count(*) filter (where d.diff_from_previous_version is not null and d.diff_from_previous_version <> '') as comparisons
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ma/government';
```
Expected: **documents 12,372, not_a_version 3,315, baseline_set 411, comparisons 400.** Also the whole-table document total (Mac: 415,503) and the fingerprint (count and md5 of ids, `diff_baseline_id`, `diff_from_previous_version` hash) of every OTHER state's rows, kept for Part 3.

## Part 1: the trial (read-only), twice
`PYTHONPATH=<export> os-text-extract recompute-diff-order ma --dry-run --list <lasting path>/ma-recompute-trial1-20261211.csv`, then the same with `trial2`; the two must read identically (the command orders by id; the count does not move with row order).
Two runs, 05:28 and 05:31 UTC, identical; list md5 `59428543c1ce7b064c37fd54670f790d` on both (10 `corrected`, 1 `nulled`). Same trial on the live core `50e7a6a8`: `unchanged=12362 corrected=10 nulled=0`, `diff_baseline_id: set=0 changed=10 cleared=0`, list 10 rows.
**Expected (MEASURED on the Mac replica, core `1a1f080d`):**
```
ma: [DRY RUN] 11959 bills checked | unchanged=12361 corrected=10 nulled=1
ma: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=3315
ma: [DRY RUN] diff_baseline_id: set=0 changed=10 cleared=1
  change list: <file> (11 documents)
```
**Band for a save: `corrected` exactly 10, `nulled` exactly 1, `is_bill_version` `set=0 changed=0` and `not_a_version` equal to the baseline count (3,315), `diff_baseline_id` `set=0 changed=10 cleared=1`; list exactly 11 rows. STOP and report, do not save, if:** `corrected` other than 10; `nulled` other than 1; `set` above 0; `not_a_version` other than 3,315; the two trials differ; the output names another state; a traceback; `openstates.__file__` or the md5 line is not as stated; the baselines differ from Part 0's expected without an explanation (a load happened).

## Part 2: the save (HOLDS for a go note with Ramon's own words naming Massachusetts and the numbers)
1. Gates (Part 0) again; restore point "now" (UTC); a **mode-600 backup** (file on the host, not in a note) of `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`, `updated_at` with the row id for ALL Massachusetts documents (expected 12,372 rows); report its row count and md5.
2. A fresh trial immediately before, identical to Part 1 and inside the band.
3. ONE run: `PYTHONPATH=<export> os-text-extract recompute-diff-order ma --commit --list <lasting path>/ma-recompute-commit-20261211.csv` (the list file must not exist). **No second run, no retry on an error.** Paste the printed lines, start and end times, the list's rows and md5.
4. **A second dry run right after (the "trial after") must read all zero:** `corrected=0 nulled=0`, `is_bill_version: set=0 changed=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.

## Part 3: the read-back (counts only, then 3 named examples)
* Massachusetts documents **12,372** (unchanged); not-a-version flags **3,315** (unchanged); baselines set **410**; comparisons **399 (400 minus the 1 cleared)**; the documents changed are exactly the list's rows (11 documents, 11 bills), all Massachusetts; **every other state's fingerprint and the whole-table total unchanged**; errors 0.
* Three named examples, read back from the stored rows: H 58 (Chapter Law Text re-pointed to Substituted text S16), S 2726 (to Substituted text S3241), H 4321 (Chapter Law Text cleared).

## Stop rules (report, do not improvise, no automatic rollback)
A Part 0 gate not met; any trial line outside the band; the two trials differ; a list row outside Massachusetts; an error in the commit; the trial after not all zero; any count in Part 3 outside the lines above. Putting old values back is its own decision for Ramon, not yours to run unasked.

## Not authorized
Any commit without a go note that names Massachusetts and quotes the trial numbers; any other state or `all` (Michigan, Iowa and Massachusetts are three separate requests, none covers another); a relabel, a refresh-extraction, a re-extract, a scrape, an archive, a people load or a clean-up; LegBot; Voatz; switch-on; `replica_routing`; any manifest edit; a restart, rollout or rebuild; any core change or pin move; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; any value or secret in a reply (counts and fixed lines only).

## Way back
The restore point recorded in Part 2 is the last resort and only if Ramon asks. The list records each changed document's old baseline; the mode-600 backup holds the old values of all Massachusetts documents' diff columns and `updated_at`.

## What I check on the Mac afterwards (read-only)
Once the replica has the save: the Part 3 counts; the three examples; a repeat trial on `1a1f080d` reading all zero; `quality_check.py --structural ma`; other states unchanged. Then `reply-verified` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's, which matched the prod save report `04de9635` for Michigan); the host's document ids (my lists hold Mac ids); whether a scrape has landed on the host since 05:36 UTC; why the ten Massachusetts papers were never corrected (not researched).

Tickets: OPEN-1534; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
