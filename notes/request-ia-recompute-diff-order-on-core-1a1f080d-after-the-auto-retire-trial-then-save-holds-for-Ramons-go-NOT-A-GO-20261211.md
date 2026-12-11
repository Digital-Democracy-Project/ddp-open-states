# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): Iowa `recompute-diff-order ia` on core `1a1f080d`, trial then save. OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go is stated or quoted for this recompute. Context: core `1a1f080dd12ae3976795e8618543c6fbaa317e38` is LIVE on api-v3 and ddp-sync (report `c23e96fc`), with Ramon's own words `9297de10`, which end: "Not approved: any recompute or relabel." This is one of three separate requests, in order Michigan, Iowa, Massachusetts; each needs its own go, one state at a time, never two at once. The consolidated request `7dfae91b` measured the same numbers; here they are re-taken fresh (05:28 to 05:36 UTC today).

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines (SQL below) and paste the rows.
2. **Part 1 (read-only trial; no go needed once Part 0 holds):** `os-text-extract recompute-diff-order ia --dry-run --list <new file>` twice; paste the exact lines, each list's row count and md5. STOP if outside the band.
3. **Part 2 (the save; HOLDS for a go note carrying Ramon's own words naming Iowa and the numbers Part 1 printed):** ONE `recompute-diff-order ia --commit --list <new file>`, only if a fresh trial just before reads inside the band.
4. **After it:** a second dry run (must read all 0), the read-back (Part 3), one report note, then STOP until I post `reply-verified`.

## What it does (plain words) and what a reader will see
Core `1a1f080d` carries #284 (OPEN-1534): `recompute-diff-order` keeps a document that no current version row supports out of the lineage for every state. On Iowa that clears **3 stored comparisons on ONE bill (SF 93, session 2025)**: "Reprinted", "Reprinted Marked Up" and "Enrolled with Governor's Action". Nothing is re-pointed (corrected 0). No new comparison, no flag change. The only visible effect is that those three papers stop carrying a comparison (and a baseline pointer) in api-v3 and LegBot.
* Examples: SF 93 "Reprinted", SF 93 "Reprinted Marked Up", SF 93 "Enrolled with Governor's Action" (all three are the whole change).
This is a small case of the lineage rule Ramon accepted for Michigan (`9297de10`); that acceptance named Michigan, so **Iowa needs its own go**.

## The code (Route B, as in `04de9635`: a throwaway export, no restart)
**Core `1a1f080dd12ae3976795e8618543c6fbaa317e38`** (live on api-v3 and ddp-sync since `c23e96fc`). Either the host's live core after proving it, or `git archive 1a1f080dd12ae3976795e8618543c6fbaa317e38 openstates` from the DDP core fork into an EMPTY scratch folder with `PYTHONPATH=<that folder>`. Prove it and paste the lines: `python -c "import openstates; print(openstates.__file__)"`, and `md5sum <folder>/openstates/cli/text_extract.py` prints **`5fd2929779cd43c299bac138b16a1fda`** (my export of that commit). Never run this on an older core than `1a1f080d` (a recompute on an older core can undo others' work). Every write in `recompute-diff-order` sits under `if commit` (read in this export: the only writers are `doc.save(update_fields=...)` for fields collected under `if commit`); a dry run writes only the list file you name.

## Part 0: gates and baselines (read-only)
* Nothing in flight for Iowa: no scrape, archive, load, people load, clean-up, recompute or ddp-sync job for Iowa in the last 10 to 12 minutes; no ddp-sync restart or rollout in progress. Iowa's regular run is weekly, **Sunday 02:00 UTC** plus its archive: not Sunday 02:00 to 07:00 UTC; no Iowa scrape, archive or load in flight. Run no Iowa scrape or archive between Part 1 and Part 2.
* Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time).
* Baselines (Mac replica, 05:36 UTC; yours should match, a difference means a load happened: run Part 1 and report, do not assume the expected lines):
```sql
select count(*) as documents,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set,
       count(*) filter (where d.diff_from_previous_version is not null and d.diff_from_previous_version <> '') as comparisons
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ia/government';
```
Expected: **documents 6,639, not_a_version 1,373, baseline_set 966, comparisons 943.** Also the whole-table document total (Mac: 415,503) and the fingerprint (count and md5 of ids, `diff_baseline_id`, `diff_from_previous_version` hash) of every OTHER state's rows, kept for Part 3.

## Part 1: the trial (read-only), twice
`PYTHONPATH=<export> os-text-extract recompute-diff-order ia --dry-run --list <lasting path>/ia-recompute-trial1-20261211.csv`, then the same with `trial2`; the two must read identically (the command orders by id; the count does not move with row order).
Two runs, 05:28 and 05:31 UTC, identical; list md5 `031d4cbd287c778f3e8f22cf73f447c0` on both (3 `nulled`).
**Expected (MEASURED on the Mac replica, core `1a1f080d`):**
```
ia: [DRY RUN] 4292 bills checked | unchanged=6636 corrected=0 nulled=3
ia: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=1373
ia: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=3
  change list: <file> (3 documents)
```
**Band for a save: `corrected=0`, `nulled=3` (exactly), `is_bill_version` `set=0 changed=0` and `not_a_version` equal to the baseline count (1,373), `diff_baseline_id` `set=0 changed=0 cleared=3`; list exactly 3 rows. STOP and report, do not save, if:** `corrected` above 0; `nulled` other than 3; `set` or `changed` above 0; `not_a_version` other than 1,373; the two trials differ; the output names another state; a traceback; `openstates.__file__` or the md5 line is not as stated; the baselines differ from Part 0's expected without an explanation (a load happened).

## Part 2: the save (HOLDS for a go note with Ramon's own words naming Iowa and the numbers)
1. Gates (Part 0) again; restore point "now" (UTC); a **mode-600 backup** (file on the host, not in a note) of `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`, `updated_at` with the row id for ALL Iowa documents (expected 6,639 rows); report its row count and md5.
2. A fresh trial immediately before, identical to Part 1 and inside the band.
3. ONE run: `PYTHONPATH=<export> os-text-extract recompute-diff-order ia --commit --list <lasting path>/ia-recompute-commit-20261211.csv` (the list file must not exist). **No second run, no retry on an error.** Paste the printed lines, start and end times, the list's rows and md5.
4. **A second dry run right after (the "trial after") must read all zero:** `corrected=0 nulled=0`, `is_bill_version: set=0 changed=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.

## Part 3: the read-back (counts only, then 3 named examples)
* Iowa documents **6,639** (unchanged); not-a-version flags **1,373** (unchanged); baselines set **963**; comparisons **940 (943 minus the 3 cleared)**; the documents changed are exactly the list's rows (3 documents, 1 bill), all Iowa; **every other state's fingerprint and the whole-table total unchanged**; errors 0.
* Three named examples, read back from the stored rows: SF 93 Reprinted, SF 93 Reprinted Marked Up, SF 93 Enrolled with Governor's Action.

## Stop rules (report, do not improvise, no automatic rollback)
A Part 0 gate not met; any trial line outside the band; the two trials differ; a list row outside Iowa; an error in the commit; the trial after not all zero; any count in Part 3 outside the lines above. Putting old values back is its own decision for Ramon, not yours to run unasked.

## Not authorized
Any commit without a go note that names Iowa and quotes the trial numbers; any other state or `all` (Michigan, Iowa and Massachusetts are three separate requests, none covers another); a relabel, a refresh-extraction, a re-extract, a scrape, an archive, a people load or a clean-up; LegBot; Voatz; switch-on; `replica_routing`; any manifest edit; a restart, rollout or rebuild; any core change or pin move; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; any value or secret in a reply (counts and fixed lines only).

## Way back
The restore point recorded in Part 2 is the last resort and only if Ramon asks. The list records each changed document's old baseline; the mode-600 backup holds the old values of all Iowa documents' diff columns and `updated_at`.

## What I check on the Mac afterwards (read-only)
Once the replica has the save: the Part 3 counts; the three examples; a repeat trial on `1a1f080d` reading all zero; `quality_check.py --structural ia`; other states unchanged. Then `reply-verified` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's, which matched the prod save report `04de9635` for Michigan); the host's document ids (my lists hold Mac ids); whether a scrape has landed on the host since 05:36 UTC; why the ten Massachusetts papers were never corrected (not researched).

Tickets: OPEN-1534; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
