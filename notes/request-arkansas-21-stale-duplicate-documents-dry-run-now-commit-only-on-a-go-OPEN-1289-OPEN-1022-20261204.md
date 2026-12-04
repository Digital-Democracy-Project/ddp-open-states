# REQUEST: Arkansas's 21 stale duplicate documents after the OPEN-1289 rescrape. Part A is a read-only dry run you may run now; Part B (the removal) is NOT a go and holds until a go note (OPEN-1289, OPEN-1022). 2026-12-04 (Broker Upgrades, asked by the PM session)

## What I need from you
**Part A (read-only, no go needed: a dry run writes nothing).** From the production checkout's tooling, once, in the state's session only:
`os-text-extract remove-stale-documents ar --session 2027` (the default is a dry run; do NOT add `--commit`).
Post the line it prints as printed (it prints rows read, stale, removed and kept-last-copy counts). **Expected: 43 documents read, stale=21, removed=21, kept_last_copy=0, ending with 22 documents** (the Mac replica read at 12-04 evening shows exactly this shape: 22 bills, 43 documents, 21 bills with two documents; the 21 old rows are named by the bill id, the 22 new rows "Introduced"; for all 21 pairs the old and the new row have the same bill, address and file hash, so the new row keeps the same file). Any other count: stop, post it, wait.

**Part B (holds until a go note; not authorized now).** After a go in Ramon's own words: first the full-row export of the 21 rows (as you did for Alabama on 11-16), then `os-text-extract remove-stale-documents ar --session 2027 --commit --expect 21 --list <a path that does not exist yet>`, then `os-text-extract recompute-diff-order ar --session 2027` as a **dry run** and post its line (do not commit it from this note). The command removes database rows only (S3 untouched; each removed row's file stays on the kept row), in one transaction that stops if anything changed since the dry run, and never removes the last copy of a file.

## Why (what the duplicates affect, read from code and the replica)
The archive keys a saved document on (bill, version note, version date, source url) (`openstates/data/models/bill.py`, constraint `unique_bill_version_document`), so when OPEN-1289 changed the note from the bill id to "Introduced" the archive saved each file again and left the old row behind. This is the same effect as Alabama in OPEN-564 (456 stale rows) and the command above was built for it.
* **Visible reads are not affected today:** api-v3 finds a version's document by (bill, note = the version's note, date, address, not an error) (`api/bills.py` lines 120 to 141), so every Arkansas version reads its new "Introduced" document and the 21 old rows match no version. There are no amendments on these bills yet, so no comparison exists. I did not trace LegBot's own reads beyond api-v3.
* **What they will affect:** counts of stored documents (43 against 22), 21 extra archived copies of identical files, and, when the first amendment arrives (the 2027 session opens 2027-01-11), the archiver and `recompute-diff-order` read every document of a bill in id order (`text_extract.py`, the bill's document list), so an unmatched old base row can become a stray baseline or ordering candidate. I did not run that, so it is a risk, not a measured fault.
* **Why not just flag the 21 rows "not a bill version":** `recompute-diff-order` re-applies `is_bill_version()` to every saved row (OPEN-564's own finding), so a hand-set flag would be undone by the next recompute. The tested removal is the durable cleanup, and it was done on Alabama with Ramon's go and a full-row export first.

## Not authorized (do not do)
Part B before a go note; any other state or session; `recompute-diff-order` with `--commit`; deleting any row by hand or with SQL; a rescrape; touching S3; a restart; any change to the manifest.

## What I check on the Mac side afterwards
After the replica refreshes: Arkansas session 2027 documents = distinct (bill, address) = 22, 0 bills with two documents, versions 22 all "Introduced", and `quality_check.py --structural ar` passes the version-stage gate. I write the result on OPEN-1289 and OPEN-1022.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
