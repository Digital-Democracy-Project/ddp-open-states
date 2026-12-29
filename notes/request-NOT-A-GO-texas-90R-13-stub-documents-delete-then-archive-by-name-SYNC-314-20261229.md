# REQUEST (NOT A GO; nothing to run until Ramon's own words at production): replace the 13 Texas 90R "coming soon" placeholder documents (SYNC-314; State Specific Handling, 2026-12-29)

## What I need from you
**Now: only read the plan and say if anything in it is wrong. Nothing runs until a go note quotes Ramon's own words.** The plan is the Arkansas routine of 12-20 (OPEN-1762), unchanged in shape.

## Why
13 Texas 90R documents hold a 135-character page saying "This version is not currently available, but is coming soon" instead of bill text. The legislature serves the real text now (checked for HB 1642 and HB 1650: HTML and PDF both answer 200 at the same address). Our archive never fetches a document again once it has an archive copy (`existing.is_error or existing.archive_location`, keyed on note, date and address, PRIMITIVES OPEN-1778), so **the Saturday 16:00 UTC Texas run on 2027-01-02 will NOT refresh them**; they must be deleted first, then archived again. LegBot correctly declined all 8 newest ones (SYNC-314).

## The 13 documents (ddp_bill_version_document ids from the Mac copy of production: please prove each id on your side before anything runs)
`570790` HB 1478, `581010` HB 1551, `584391` HB 1572, `584373` HB 1605, `584407` HB 1611, `587464` HB 1642, `587457` HB 1643, `587449` HB 1644, `587456` HB 1645, `587458` HB 1647, `587454` HB 1648, `587463` HB 1649, `587455` HB 1650. All text/html, 135 characters, archived, not error rows, each bill has one "Introduced" version (two links: HTML and PDF; only the HTML has a saved document row).
Baselines on the Mac copy (compare with yours): Texas documents in session 90R = 2,272; 892 of them already hold a stored comparison; the 13 hold none.

## Steps (each only on the go note; stop rules below)
1. **Gates:** the command is present (`os-text-extract delete-documents --help` from a throwaway core worktree at a merged commit on PYTHONPATH: print `git rev-parse HEAD` and `openstates.__file__`); record "now" as the restore point; no Texas run in flight (a second trigger answers 409); not inside the broker's :10/:40 import ticks +-3 minutes; not 05:00 to 08:20 UTC, not within 20 minutes of 03:00 UTC; the Mac LegBot is running (it is not stopped for this).
2. **Dry run first, report the exact lines, do not commit:** `os-text-extract delete-documents tx --ids 570790,581010,584391,584373,584407,587464,587457,587449,587456,587458,587454,587463,587455 --expect 13` (the command's own flag names). Expected: 13 rows listed, all Texas, all "Introduced", 135 characters, 0 referenced. Keep the command's printed copy of the rows.
3. **Commit part (holds for the go note):** the same line with `--commit` (once, no retry by hand; one transaction; aborts on a wrong count, a missing id, a row of another state or a referenced row).
4. **One Texas archive by name, once:** the same trigger the earlier Texas archive used (`POST /trigger/openstates-archive/tx`, session 90R only if the trigger takes it, as the 12-15 run did with `?sessions=90R`). **Expect it to fetch about 13 documents (13 HTML; up to 26 if the PDFs are fetched too) plus any NEW 90R document the 12-29 run added after my baseline; a count far above that is a stop.** Pace is the archive's own (one fetch every few seconds, 13 to 26 fetches in all; no hand-rolled requests).
5. **Read back (counts and ids only):** the 13 documents are no longer 135-character placeholders (lengths in the thousands: HB 1642's page is about 15 KB, HB 1650's about 44 KB); Texas 90R documents back to 2,272 + any new ones; no other state's counts changed; the archive summary line (`fetch_errors`, `blocked`, `persist_errors`, `s3_unverified` all 0). **`recompute-diff-order tx` as a DRY RUN only** (expect `corrected=0 nulled=0`); no commit of it.
6. **Then, not yours:** a LegBot pass for these 13 bills belongs to CAMS and LegBot upgrades (I ask them for the LegBot step after your read-back).

## Stop rules (report and stop, no retry on a guess)
Dry run lists other than exactly these 13 rows or a count other than 13; any listed row referenced or of another state; the command missing; a Traceback; the commit deletes anything else; the archive count far above expectation, any `fetch_errors`, `blocked`, `persist_errors` or `s3_unverified` above 0, a 403, 429 or challenge page; a Texas run in flight.

## Rollback
The deleted rows are saved by the command's printed copy and are re-creatable: a deleted row only loses a 135-character placeholder, and the archive objects stay in the versioned bucket. If the archive fails, the 13 bills simply have no saved document until the next archive run saves them (they are not referenced elsewhere); nothing else is touched.

## Not authorized
Any other state, any other Texas session, any other document, `all`, a retry, a scrape, a restart, a commit of `recompute-diff-order`, or running steps 3 and 4 without a go note quoting Ramon's own words.
