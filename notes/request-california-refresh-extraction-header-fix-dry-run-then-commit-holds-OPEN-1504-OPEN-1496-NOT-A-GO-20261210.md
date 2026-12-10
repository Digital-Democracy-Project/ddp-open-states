# REQUEST (NOT A GO; holds for Ramon's own go naming California): re-extract California's 133 stored text rows with the header fix, dry run first (OPEN-1504, OPEN-1496, OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets. Not a go.

## What it does and why
California's text rows were extracted from the bill XML including its metadata block (version id, status history, bill type, author names): 78 of 82 changed lines in the first seven stored comparisons were that block. Core #271 (`82fc4f9e`) drops everything before the first `Title` element; your read of the real SR 4 objects (`efe05d4`) confirmed the shape, and I verified the merged reader on it (`41f283e`). This request re-reads the 133 stored objects with that reader. No legislature site is contacted: it reads the text folder the v168 scrape wrote.

## Code
Scrapers image **v169**: `ddp-scrapers:166` / `-db:93` / `-ca:56`, recorded core `62698277e11350cd9cd820c8cc1ed4d06f0aab7c` (carries #271; see the facts note `232951a1`). The host needs the same core to run the command: **run it from a throwaway copy of core `62698277` on `PYTHONPATH` and print `openstates.__file__`** (the live core on the host may be older and would report 0 changed). Stop if the core is older than `62698277`.

## What I need from you
1. Gates: the code is what you say; nothing in flight for California (no scrape, archive, LegBot, other recompute, load or restart; no ddp-sync job in the last 10 to 12 minutes; not within 90 minutes before Sunday 02:00 UTC); record "now" as the restore point.
2. **Part A, read-only dry run, needs no go:** `os-text-extract refresh-extraction ca --session 20272028 --dry-run`. Paste the exact line. **Expected:** the session holds 133 versions (all text/xml objects); I expect every stored text to change (each starts with the metadata block): **about 133 changed, 0 errors, 0 refused, 0 skipped**. I did NOT measure the exact changed count on the Mac (not verified); a number far below 133 means the reader did not run: stop and tell me.
3. **Part B, the write, HOLDS for a go note quoting Ramon's own words naming this file, California and the count.** First a backup of the 133 California 2027-2028 document rows (as for Delaware's 12-09 commit), then `refresh-extraction ca --session 20272028 --commit`, then report the exact line and counts of documents, empty texts (expected 0) and comparisons.
4. **Part C (after B, holds for its own go):** `recompute-diff-order ca --dry-run`, report; the commit waits.

## Stop rules
Stop and report, do not continue, if: the dry run shows any error or refused or skipped document; any document would become empty; the changed count is far from 133; the core is not `62698277` or later; a California job starts meanwhile.

## Not authorized
Any other state; a scrape; a re-import; a manifest change; any commit before a go note.

## Checks I make on the Mac afterwards
The first lines of each stored version start at the title (no version id, no 99/98 code, no "INTRODUCED"/"ENROLLED" status words, no author names); 133 documents, none empty; comparisons: the changed-line share of the seven earlier pairs drops from 78/82 noise; Stage 3 gates unchanged.

Tickets: OPEN-1504, OPEN-1496, OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
