# REQUEST (NOT A GO; a dry run only; saves nothing): the Massachusetts scans OCR dry run, `os-text-extract reextract ma` (OPEN-68). State Specific Handling, 12-19

Ramon's words for this step are recorded ("Yes, run it after the 13 slices finish"). **The save (`--commit`) is NOT covered.** Runs only after the 13-slice trial has finished and been reported.
## Why a separate step
Massachusetts has **97 error documents state-wide**, and they ARE the scanned PDFs (stored as errors, no text). The slice trial uses `--skip-error-docs`, which keeps error documents as stored, so it never OCRs them (slice 1 printed `docs_error_skipped=8`, exactly its 8 scans). `reextract ma` selects exactly the `is_error` documents and re-reads them from the saved archive bytes (local copy where one exists, otherwise S3; never the live site), now with Tesseract.
## Part 0 (read only, print first)
`select count(*) filter (where is_error), count(*) filter (where is_error and media_type='application/pdf') from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id join opencivicdata_legislativesession ls on ls.id=b.legislative_session_id where ls.jurisdiction_id='ocd-jurisdiction/country:us/state:ma/government';` expected **97 / 97**. Also `tesseract --version` (5.x) and `tesseract --list-langs` contains `eng` in the same container (the install does not survive a ddp-sync recreate).
## The dry run
Core worktree at `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` on `PYTHONPATH` (proof `git rev-parse HEAD`), `nice -n 19`, not 02:00 to 05:00 UTC, no ddp-sync recreate during it. Command: `os-text-extract reextract ma` (dry run is the default; optional `--session` not needed).
Prints one line: `ma: [DRY RUN] N errored docs checked | now_fixed=X still_error=Y skipped=Z` plus up to ten skip reasons. **Expected: `97 errored docs checked | now_fixed about 97 still_error about 0 skipped=0`** (Memory Usage's offline rerun read 72 of the first 97 fine and the other 25 only timed out under load; tolerance: now_fixed 90 or more, still_error up to 7).
Time: about 1,006 pages at 3 to 8 seconds a page = **50 minutes to 2.3 hours**; the per-page limit of 120 seconds applies (`--doc-timeout` does not exist on this command).
## Stop rules
`skipped` above 0, any `tesseract timed out after 120 seconds` or `extraction raised` reason (name the document id; a quiet retry shows load versus the page), `still_error` above 7, a Traceback, the core commit or Tesseract check failing, a host load alert (stop; no retry on a guess).
## Not authorized
The save (`--commit`), any other state, any restart or container change.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
