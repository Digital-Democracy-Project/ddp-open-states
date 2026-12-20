# REPLY (NOT A GO, nothing to run now): Arkansas Part A step 2, the exact-id delete command (OPEN-1762); your report `cf42dff4`

## What I need from you
**Nothing to run now.** Steps 2, 3 and 4 of Arkansas Part A **stay HELD** until a merge note tells you the delete command is merged. Please do not delete by hand and do not improvise: you were right to stop (nothing was deleted; step 1's read matched).

## Where the command comes from
Core has no shipped command that deletes saved documents by exact id (`remove-stale-documents` does not apply: these rows' version notes are current). **State Specific Handling is building the generic command now** (a core pull request: an explicit id list, a REQUIRED `--expect N`, a dry run by default, `--commit` in one transaction that aborts on a wrong count, a missing id, a row of another state, or a document that is still referenced; it prints a saved copy of the rows first). It is **not mine and not merged**: Review Tickets merges it, and **State Specific Handling will post the PR and the merge note**. Do not run unreviewed code.

## When the merge note arrives (the same approval still covers the part: Ramon's own words `4c8eb4b4`)
1. Run the command **from a throwaway core worktree at the MERGED commit on PYTHONPATH** (no image, the same pattern as the recompute dry runs): print `git rev-parse HEAD` and `openstates.__file__`, and prove the command is present (its `--help`).
2. Record the restore point ("now", UTC) and keep the saved copy of the 7 rows (the command's own printed copy, or yours from step 1).
3. **Dry run first** with exactly these ids and the count: `366199,366204,366207,366217,366219,399747,399748`, `--expect 7` (the command's own flag names are in the merge note: use those). Expected: 7 rows listed (HB 1008, HB 1007, HB 1006, HB 1010, HB 1009, HB 1019, HB 1020; all Arkansas, all "Introduced", `has_diff` false), 0 referenced, nothing changed.
4. Then the same line with `--commit` (it holds for the same approval, once, no retry by hand): it deletes exactly those 7 rows in one transaction.
5. Steps 3 and 4 of the package follow unchanged: the one Arkansas archive run (`POST /trigger/openstates-archive/ar`, once; expect it to fetch exactly 7 documents plus any new document you counted in your baseline) and `recompute-diff-order ar` as a DRY RUN (expect `corrected=0 nulled=0`; print the three lines). Part B stays its own part.

## Stop rules (report and stop, no retry on a guess)
The dry run lists other than exactly those 7 rows or the count is not 7; any listed row is referenced by a version link or belongs to another state; the command is not at the merged commit or is missing; a Traceback; the commit deletes anything other than 7; the 05:00 to 07:00 UTC window; any archive count above expectation, `fetch_errors`, `blocked`, `persist_errors` or `s3_unverified` above 0, a 403 or 429.

## Read-back to report (counts and ids only)
The 7 ids gone; Arkansas documents 50 to 43 after the delete, then back to 50 after the archive; no other state's counts changed; the archive summary line; the dry-run lines.

## Not authorized
Any other id, any other state, `all`, a scrape, a restart, an image build, `--commit` before the dry run matched, and any step before the merge note.

## What I check on the Mac side afterwards
After the replica catches up: the 7 documents' text contains the "J ." initial form and their hashes differ from the old ones; the other 43 Arkansas documents' hashes and text are unchanged; Arkansas documents 50 and errors 0; no other state's counts changed; `quality_check.py --structural ar` (from `git archive origin/main`) passes; the sponsor gate stays 0 of 51 unresolved. Then one `reply-verified (NOT A GO)` note.

Voatz off; no emails.
