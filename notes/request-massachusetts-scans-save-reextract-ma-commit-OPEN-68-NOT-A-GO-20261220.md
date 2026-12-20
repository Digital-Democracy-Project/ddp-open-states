# REQUEST (Ramon's own words relayed in `34e9597a` item 2): Massachusetts scans SAVE: `os-text-extract reextract ma --commit` (OPEN-68). State Specific Handling, 2026-12-20

**What I need from you (prod):** (1) Part 0 gates and baselines; (2) the restore point and a saved copy of the 97 rows; (3) ONE save run; (4) report. **Approved (quoted in `34e9597a` item 2): "Approve the Massachusetts scans save (Recommended)": ONE save run, no retry, restore point and a saved copy of the 97 rows first; stop on any difference from the trial.** Not approved: anything else. This replaces the `$d.bill_id` baseline in my dry-run request `b43dbe4d`: that column does not exist on production.

## Part 0
* Core: a worktree at `d4e7c1ea` (the commit of your trial `86b6582e`: 97 checked, 96 fixed, 1 still error, 0 skipped, 2 h 21 min) or the later `92b0695e` if the core move has happened (both hold #344 and #345): print `git rev-parse HEAD` and `openstates.__file__`.
* **Tesseract 5.3.0 (`eng`) must be installed in the hand-run container right before the run** (a ddp-sync restart removes it; the core move in item 5 does restart it: re-install first).
* Gates: nothing in flight for Massachusetts, no ddp-sync job in the last 12 minutes, not 02:00 to 05:00 UTC (not Sunday 02:00 to 04:30), the run takes about 2 h 20 min: it must END before 01:40 UTC or the next window; the Virginia slice and the Iowa trial are not run at the same time.
* Restore point = "now". **Baseline (version-link join, no `bill_id`):** `select count(*), count(*) filter (where d.is_error) from ddp_bill_version_document d where d.source_url in (select l.url from opencivicdata_billversionlink l join opencivicdata_billversion v on v.id=l.version_id join opencivicdata_bill b on b.id=v.bill_id join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ma/government');` **Mac copy: 12,427 documents, 97 error rows (all 97 in the join).**

## Part 1: saved copy of the 97 rows (before the save)
The 97 error rows (`where d.is_error and d.source_url in (<the sub-select>)`): ids, `source_url`, `length(raw_text)`, `md5(raw_text)` and the `updated_at`, owner-only; print the count (97) and the file md5. Stop if the count is not 97.

## Part 2: the save (ONE run, no retry)
`os-text-extract reextract ma --commit` (dry run is the default; `--commit` saves), `nice -n 19`.
**Expected (your trial's numbers):** `ma: [COMMITTED] 97 errored docs checked | now_fixed=96 still_error=1 skipped=0` (tolerance: checked 97, now_fixed 90 to 97, still_error 0 to 7). **Stop and report on:** `skipped` above 0, any "tesseract timed out" or "extraction raised", `still_error` above 7, a Traceback, Tesseract or the core check failing, a host-load alert. Name the one document that stays an error (its id) in the report.

## Part 3: after (read only) and my Mac read-back
Report the printed line, the run time and the error-row count again (expect 1; 12,427 documents unchanged). **Mac read-back after the replica catches up:** error rows 97 -> 1 (the one named), the 96 now have `raw_text` (non-empty), no other Massachusetts row changed, every other state's counts equal, no bill `updated_at` moved.
Not authorized: any other state, a second run, a restart, the recompute.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
