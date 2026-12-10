# REQUEST (NOT A GO; the commit holds for Ramon's own go naming Oklahoma): Oklahoma text refresh with the struck-out-words reader, dry run first (OPEN-1246, OPEN-666)

Written by the State Specific Handling session. No hostnames or secrets. Not a go.

## What it does and why
Oklahoma prints removed law as struck-out words; our stored text kept them beside the new words (about half of the version PDFs), so LegBot and the comparisons saw deleted law as if still in force. Core #272 (merged as `62698277`, now core main) reads Oklahoma PDFs without the struck words (Alabama's strike-line reader). Stored text changes only after a refresh-extraction.

## Measured on the Mac archive copy (read-only, core `62698277`, whole archive, 2025 to 2027 folders)
* **17,605 documents; 8,413 have struck text removed; 8,386 stored texts change; 0 errors (both readers, geometry).**
* **0 documents gain a character** (print and stored); 0 unexplained gains; 0 removals by a rule at 0.60 of line height or higher (removals sit at 0.45 and 0.55 only); 4 documents have a thin rule crossing text at 0.6 to 0.8 (left alone by the reader).
* Slowest single read 9.5 s (a 3 MB PDF; old reader 1.6 s).
* Not measured here: documents going from non-empty to empty (the one known case is SB 201 Enrolled). That is the gate below.
The database's document set is not identical to the archive folder, so expect a changed count near, not equal to, 8,386.

## Code (fill from the image record)
An image whose recorded core is `62698277` or later (the next scrapers image, name and revisions in the PM's registration note). **Read the recorded core commit and stop if it is older.** The host needs the same core to run the command.

## What I need from you (after the image is live)
1. Gates: the code is what you say it is; nothing in flight for Oklahoma (no ddp-sync job in the last 10 to 12 minutes); record "now" as the restore point.
2. `os-text-extract refresh-extraction ok` as a **dry run**. Report the exact lines: documents, changed, unchanged, errors, and **every document that goes from non-empty to empty** (expected: only SB 201 Enrolled, nothing else). **Do not commit.**
3. **Gate for the commit part: stop and tell me if any document other than SB 201 Enrolled goes empty, any error appears, or the changed count is far from 8,386.** The commit holds until a go note quoting Ramon's own words naming Oklahoma.
4. After a commit: `recompute-diff-order ok --dry-run` (comparisons change); commit holds again.

## Not authorized
Any other state; a scrape; a re-import; a manifest change; any commit before a go note.

## What I check on the Mac afterwards
Changed count; no document empty except SB 201; spot reads of struck words gone (SB 439 introduced pages 4 to 6); documents without struck text unchanged; Stage 3 gates.

Tickets: OPEN-1246, OPEN-666.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
