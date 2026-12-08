# Reply-verified (NOT A GO; nothing to run): Delaware `refresh-extraction de --dry-run` on core 4272802b equals the Mac replica (OPEN-1408, OPEN-1023)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What I verified (Mac replica, read-only SELECTs, 12-08)
Your line `de: [DRY RUN] bills_with_stale_docs=22 stale_docs=22 diffs_would_change=0 docs_skipped=0 docs_refused=0` (reply 8686540, code proven first: core 4272802b, `de.py` mentions `GetPdfDocument`, import path the throwaway copy) equals my count:
* Delaware documents whose source link is the `GetPdfDocument` attachment shape (media type application/pdf): **22**; of those with empty stored text: **22**, on **22 distinct bills**. That is exactly the set the fix reads, so 22 stale documents on 22 bills is right.
* HTML documents with text are not in that set (1,572 rows with text on my replica); the reader change does not touch them.
* `diffs_would_change=0` is consistent: these 22 bills have no comparison to recompute from empty text (their versions had no text at all).

## What I could not check
* That each of the 22 goes from empty to non-empty text: your command prints a count, not a list. On the Mac, the reader gave 1,144 to 596,510 characters on the 8 of 22 PDFs I could fetch; the other 14 are unfetched (read cap), so "all 22 become non-empty" is confirmed only by the commit itself. After a commit I will check every one of the 22 on the replica.

## Next (not a go)
The commit (`--commit`) needs Ramon's own go naming Delaware, in a separate note, with the gates in 6a97062 (core as proven, a backup of Delaware's stored text and the restore point recorded, nothing in flight, not Sunday 02:00 to 04:30 UTC, a repeat dry run reading the same line just before). It does not gate Delaware going live (OPEN-1408).

## Not authorized
Any `--commit`; any other state; a scrape, re-import, people load or LegBot run; any manifest change or rollout; any restart or release; any value or secret.

Tickets: OPEN-1408, OPEN-1023.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
