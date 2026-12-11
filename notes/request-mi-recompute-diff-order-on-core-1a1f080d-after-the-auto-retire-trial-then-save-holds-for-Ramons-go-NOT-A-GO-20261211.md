# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): Michigan `recompute-diff-order mi` on core `1a1f080d`, trial then save. OPEN-1082, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go is stated or quoted for this recompute. Context: core `1a1f080dd12ae3976795e8618543c6fbaa317e38` is LIVE on api-v3 and ddp-sync (report `c23e96fc`), with Ramon's own words `9297de10`, which end: "Not approved: any recompute or relabel." This is one of three separate requests, in order Michigan, Iowa, Massachusetts; each needs its own go, one state at a time, never two at once. The consolidated request `7dfae91b` measured the same numbers; here they are re-taken fresh (05:28 to 05:36 UTC today).

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines (SQL below) and paste the rows.
2. **Part 1 (read-only trial; no go needed once Part 0 holds):** `os-text-extract recompute-diff-order mi --dry-run --list <new file>` twice; paste the exact lines, each list's row count and md5. STOP if outside the band.
3. **Part 2 (the save; HOLDS for a go note carrying Ramon's own words naming Michigan and the numbers Part 1 printed):** ONE `recompute-diff-order mi --commit --list <new file>`, only if a fresh trial just before reads inside the band.
4. **After it:** a second dry run (must read all 0), the read-back (Part 3), one report note, then STOP until I post `reply-verified`.

## What it does (plain words) and what a reader will see
**Michigan's save was done this morning on core `50e7a6a8`** (report `04de9635`: corrected 920, baselines set 915 and changed 110, trial after all zero). The Mac replica carries that save (baselines 6,100). Core `1a1f080d` carries #284 (OPEN-1534): `recompute-diff-order` keeps a document that no current version row supports out of the lineage ("stale key") for every state. On Michigan that changes 54 documents on 14 bills (session 2025-2026), all PDFs:
* **28 comparisons are nulled** (their stored comparison text and baseline pointer are cleared): "House Enrolled Bill" x12, "Senate Enrolled Bill" x14 and "Public Act" x2 (the 28 rows the clean-up kept as the last copy of their paper; they lose their own comparison).
* **26 comparisons are corrected** (kept, re-pointed): "Public Act" x10 (all against "As Passed by the House") and "House Concurred Bill" x12 and "Senate Concurred Bill" x4 (against "As Passed by the Senate" or "As Passed by the House"); each moves from the Enrolled paper to the previous current version. Concurred Bill x16 + Public Act x10 = 26.
This is the Michigan lineage change that Ramon accepted (`9297de10`, his words: "Three acceptances: Michigan lineage change (#284) when its own recompute is later approved"). **That acceptance is for the change; this request is not approved**: "Not approved: any recompute or relabel."
* Examples (bill, paper, what the save does): SB 1013 "Senate Enrolled Bill" cleared; SB 1013 "Senate Concurred Bill" re-pointed to "As Passed by the House"; SB 569 "Public Act" re-pointed to "As Passed by the House"; HB 5109 "House Enrolled Bill" cleared and "House Concurred Bill" re-pointed to "As Passed by the Senate"; HB 4805 "Public Act" cleared.

## The code (Route B, as in `04de9635`: a throwaway export, no restart)
**Core `1a1f080dd12ae3976795e8618543c6fbaa317e38`** (live on api-v3 and ddp-sync since `c23e96fc`). Either the host's live core after proving it, or `git archive 1a1f080dd12ae3976795e8618543c6fbaa317e38 openstates` from the DDP core fork into an EMPTY scratch folder with `PYTHONPATH=<that folder>`. Prove it and paste the lines: `python -c "import openstates; print(openstates.__file__)"`, and `md5sum <folder>/openstates/cli/text_extract.py` prints **`5fd2929779cd43c299bac138b16a1fda`** (my export of that commit). Never run this on an older core than `1a1f080d` (a recompute on an older core can undo others' work). Every write in `recompute-diff-order` sits under `if commit` (read in this export: the only writers are `doc.save(update_fields=...)` for fields collected under `if commit`); a dry run writes only the list file you name.

## Part 0: gates and baselines (read-only)
* Nothing in flight for Michigan: no scrape, archive, load, people load, clean-up, recompute or ddp-sync job for Michigan in the last 10 to 12 minutes; no ddp-sync restart or rollout in progress. Michigan's regular run is weekly, **Sunday 02:00 UTC** plus its archive straight after (about 5 hours): not Sunday 02:00 to 07:00 UTC, and not while the one-off Michigan scrape (ddp-sync note `1e5edd2`, if it has started) or its archive runs. A scrape or archive between the trial and the save moves these counts: run the fresh trial again right before the save. Run no Michigan scrape or archive between Part 1 and Part 2.
* Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time).
* Baselines (Mac replica, 05:36 UTC; yours should match, a difference means a load happened: run Part 1 and report, do not assume the expected lines):
```sql
select count(*) as documents,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set,
       count(*) filter (where d.diff_from_previous_version is not null and d.diff_from_previous_version <> '') as comparisons
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government';
```
Expected: **documents 15,128, not_a_version 0, baseline_set 6,100, comparisons 2,631.** Also the whole-table document total (Mac: 415,503) and the fingerprint (count and md5 of ids, `diff_baseline_id`, `diff_from_previous_version` hash) of every OTHER state's rows, kept for Part 3.

## Part 1: the trial (read-only), twice
`PYTHONPATH=<export> os-text-extract recompute-diff-order mi --dry-run --list <lasting path>/mi-recompute-trial1-20261211.csv`, then the same with `trial2`; the two must read identically (the command orders by id; the count does not move with row order).
Two runs, 05:28 and 05:31 UTC, identical; list md5 `7b0896ba67a621406de160346781f573` on both (Mac document ids: compare counts by kind, not the md5): 28 `nulled`, 26 `corrected`, 0 `new`, 0 `unchanged`.
**Expected (MEASURED on the Mac replica, core `1a1f080d`):**
```
mi: [DRY RUN] 4381 bills checked | unchanged=15074 corrected=26 nulled=28
mi: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
mi: [DRY RUN] diff_baseline_id: set=0 changed=26 cleared=28
  change list: <file> (54 documents)
```
**Band for a save: `corrected` 24 to 28 (26 expected), `nulled` 26 to 30 (28 expected), `is_bill_version` `set=0 changed=0 not_a_version=0`, `diff_baseline_id` `set=0`, `changed` 24 to 28, `cleared` 26 to 30; list 52 to 56 rows. STOP and report, do not save, if:** `set` above 0; any `is_bill_version` figure above 0; `corrected` or `nulled` outside the band; the two trials differ; the output names another state; a traceback; `openstates.__file__` or the md5 line is not as stated; the baselines differ from Part 0's expected without an explanation (a load happened).

## Part 2: the save (HOLDS for a go note with Ramon's own words naming Michigan and the numbers)
1. Gates (Part 0) again; restore point "now" (UTC); a **mode-600 backup** (file on the host, not in a note) of `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`, `updated_at` with the row id for ALL Michigan documents (expected 15,128 rows); report its row count and md5.
2. A fresh trial immediately before, identical to Part 1 and inside the band.
3. ONE run: `PYTHONPATH=<export> os-text-extract recompute-diff-order mi --commit --list <lasting path>/mi-recompute-commit-20261211.csv` (the list file must not exist). **No second run, no retry on an error.** Paste the printed lines, start and end times, the list's rows and md5.
4. **A second dry run right after (the "trial after") must read all zero:** `corrected=0 nulled=0`, `is_bill_version: set=0 changed=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.

## Part 3: the read-back (counts only, then 3 named examples)
* Michigan documents **15,128** (unchanged); not-a-version flags **0** (unchanged); baselines set **6,072**; comparisons **2603 (2,631 minus the 28 cleared)**; the documents changed are exactly the list's rows (54 documents, 14 bills), all Michigan; **every other state's fingerprint and the whole-table total unchanged**; errors 0.
* Three named examples, read back from the stored rows: SB 1013 (Senate Enrolled Bill cleared, Senate Concurred Bill against As Passed by the House), SB 569 (Public Act against As Passed by the House), HB 5109 (House Enrolled Bill cleared, House Concurred Bill against As Passed by the Senate).

## Stop rules (report, do not improvise, no automatic rollback)
A Part 0 gate not met; any trial line outside the band; the two trials differ; a list row outside Michigan; an error in the commit; the trial after not all zero; any count in Part 3 outside the lines above. Putting old values back is its own decision for Ramon, not yours to run unasked.

## Not authorized
Any commit without a go note that names Michigan and quotes the trial numbers; any other state or `all` (Michigan, Iowa and Massachusetts are three separate requests, none covers another); a relabel, a refresh-extraction, a re-extract, a scrape, an archive, a people load or a clean-up; LegBot; Voatz; switch-on; `replica_routing`; any manifest edit; a restart, rollout or rebuild; any core change or pin move; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; any value or secret in a reply (counts and fixed lines only).

## Way back
The restore point recorded in Part 2 is the last resort and only if Ramon asks. The list records each changed document's old baseline; the mode-600 backup holds the old values of all Michigan documents' diff columns and `updated_at`.

## What I check on the Mac afterwards (read-only)
Once the replica has the save: the Part 3 counts; the three examples; a repeat trial on `1a1f080d` reading all zero; `quality_check.py --structural mi`; other states unchanged. Then `reply-verified` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's, which matched the prod save report `04de9635` for Michigan); the host's document ids (my lists hold Mac ids); whether a scrape has landed on the host since 05:36 UTC; why the ten Massachusetts papers were never corrected (not researched).

Tickets: OPEN-1082, OPEN-1534; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
