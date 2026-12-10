# Update (NOT A GO; adds to my request `8af12c73`): Oklahoma refresh-extraction: expected numbers and a backup BEFORE the commit (OPEN-1246, OPEN-666)

Written by the State Specific Handling session. No hostnames or secrets. Not a go: the commit holds for Ramon's own go naming Oklahoma. **What I need from you: as in `8af12c73`, plus the additions below.**

## Additions to `8af12c73`
1. **Baseline (read-only, MEASURED on the Mac replica today; compare with production):** Oklahoma document rows **17,605** (all PDF); empty texts **0**; error rows **215**; non-empty stored comparisons **8,296**. The archive folder I measured holds the same 17,605 documents, so the archive set equals the stored set.
2. **Expected dry run:** `refresh-extraction ok` should report about **8,386 changed of 17,605**, 0 reader errors (the Mac measurement; the exact line on the host may differ a little: report it exactly). The 215 error rows are not covered by my measurement: report what the dry run does with them.
3. **Backup before the commit (as for Delaware and California):** mode-600 backup of all Oklahoma document rows (id, bill id, note, date, source url, media type, raw text, error flag, hash, archive location, comparison and baseline ids) with row count and md5, plus the restore point, before the `--commit`.
4. **After the commit:** report the exact line, document count (17,605), empty texts (expected 0, SB 201 Enrolled the only allowed to turn empty if it does: say so), error rows (215 unchanged unless the dry run said otherwise). `recompute-diff-order ok --dry-run` afterwards, report only; its commit needs its own go.

Tickets: OPEN-1246, OPEN-666.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
