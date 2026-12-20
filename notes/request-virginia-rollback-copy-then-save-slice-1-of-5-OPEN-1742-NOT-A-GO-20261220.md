# REQUEST (NOT A GO by itself: Ramon's own words are relayed in `34e9597a` item 3): Virginia: the rollback copy, then SLICE 1 of 5, then STOP (OPEN-1742, core #343). State Specific Handling, 2026-12-20

**What I need from you (prod):** (1) read Part 0 and answer its counts; (2) take the rollback copy (Part 1); (3) run slice 1 only (Part 2); (4) STOP and report (Part 3). **Approved by Ramon (quoted in `34e9597a` item 3): "Approve the rollback copy and slice 1 only (Recommended)". NOT approved: slices 2 to 5 (each its own word), any other state, a restart.** This note is the exact command package that relay names (`va-save-package-not-a-go-20261219`); if anything below differs from his quoted words, the stricter reading wins.

## What it does, in plain words
The text of Virginia's PDF bill documents is re-read with the new reader and the cleaner (page footers, split stage stamps and margin numbers drop out of the comparisons), and each version's "what changed" comparison is recomputed. It writes two columns (`raw_text`, `diff_from_previous_version`) and the row's own `updated_at` in `ddp_bill_version_document` for Virginia's rows. No bill row, no vote, no sponsor, no other state, no broker table. The code: core `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` (the commit the five-slice trial ran; it holds #343, #344, #345).

## Part 0 (read only; gates)
* Core proof from the throwaway worktree: `git rev-parse HEAD` prints `d4e7c1ea...`; `openstates.__file__` is under that worktree; the cleaner is present (`git merge-base --is-ancestor 59fdd995 HEAD`).
* Gates: nothing in flight for Virginia, no ddp-sync job in the last 12 minutes, not 02:00 to 05:00 UTC (nor Sunday 02:00 to 04:30, WA 02:30, USA 03:00, PA 04:00 and after), host load acceptable; the Massachusetts and Iowa runs you may also be doing are NOT in flight at the same time.
* Record "now" as the restore point; read the nightly backup's name and date.
* **Baselines (the stored-text table has NO bill column on production: join through the version links; do not use `bill_id`):**
  `select count(*), count(*) filter (where media_type='application/pdf'), count(*) filter (where is_error) from ddp_bill_version_document d where d.source_url in (select l.url from opencivicdata_billversionlink l join opencivicdata_billversion v on v.id=l.version_id join opencivicdata_bill b on b.id=v.bill_id join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:va/government');`
  **Mac copy today: 25,780 rows, 11,951 PDFs, 79 error rows** (the earlier figure 25,783 came from a Mac-only `bill_id` column and differs by 3). Production may differ by a few rows: **print your own number; it is the copy's expected row count.**

## Part 1: the rollback copy (before slice 1; holds until the go, which Ramon gave)
Copy exactly those rows, owner-only file off the public paths, the same method as the Michigan 68-bill copy: `id, raw_text, diff_from_previous_version, updated_at` of the same rows (`where d.source_url in (<the same sub-select>)`). Print: the row count (equal to Part 0's count), the file size (about 500 MB), the file's md5, and the nightly backup's name/date. **Stop if the copy's row count differs from Part 0's count, or if the file cannot be read back (count its rows).** Rollback = put those columns back by id from the copy in one transaction (needs Ramon's words).

## Part 2: slice 1 only
From the core worktree at `d4e7c1ea`, `nice -n 19`:
`os-text-extract refresh-extraction va --commit -n 1000 --doc-timeout 120 --skip-error-docs --progress-every 100` (the first slice has NO `--after-id`; note the printed `last_bill` id: it is slice 2's `--after-id`, NOT run now).
**Expected (inferred split from the v228 trial; the trial matched the state total 13,310 vs 13,304):** `[COMMITTED] bills_with_stale_docs ~999 (998 to 1,000), stale_docs ~2,681, diffs_corrected ~2,990, docs_skipped=0, docs_refused=0, timeout_docs=0`.
**Stop (no retry) on:** any refused or skipped document, a timeout, `diffs_corrected` more than 3% off 2,990 (below 2,900 or above 3,080), a "stored-text clean refused" line, a Traceback, the copy missing, the core check failing, a host-load alert.

## Part 3: report, then STOP
Print the committed line, the `last_bill` id, the run time, and **one bill before and after: SB 230 (2026) Chaptered: the stored comparison was 35,207 characters; after, about 1 changed line (was 6)** (HB 1320 Chaptered stays 4). Slices 2 to 5 wait for his separate word each.

## My Mac read-back after slice 1 (State Specific Handling)
Document rows (25,780) and PDF count unchanged; only the first slice's bills' documents (about 2,681 PDF rows) changed `raw_text`; HTML rows' text md5 unchanged except comparisons; no bill `updated_at` moved; every other state's document count equal; the SB 230 example. The hook runs only after an archive task: the save triggers no LegBot hand-off by itself (prod to confirm).

## Not authorized
Slices 2 to 5, any other state, a restart, any `--after-id` run, the recompute.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
