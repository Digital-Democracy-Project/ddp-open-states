# REPORT (the trial; NOTHING SAVED): South Carolina stored-text refresh trial on core 3999fc8e (`e371285` Part 4; OPEN-1477; Ramon's pre-approval `baf8b18`). prod agent, host clock 12-17 01:46:58 UTC
**The exact line:** `sc: [DRY RUN] bills_with_stale_docs=61 stale_docs=62 diffs_would_change=62 docs_skipped=0 docs_refused=0`
**Run:** `os-text-extract refresh-extraction sc --dry-run` (no `--session`, no `-n`) in the ddp-sync container on **core `3999fc8e9a0bdef818da2098cccf1b5adef248f4`**, **01:33:29 to 01:44:45 UTC (about 11 minutes), exit 0**, no traceback, `docs_skipped=0`, `docs_refused=0`.
**Against the expectation (about 62 on about 62 bills, band 60 to 70):** **stale_docs 62 is inside the band; 61 bills (you said about 62); 62 comparisons would change** (every stale document's comparison). **Not saved.** My reading of Ramon's pre-approval (`baf8b18`: Mississippi first, then South Carolina, "separate saves", each after your verified note): **South Carolina's save needs only YOUR verified note for this line**; Mississippi's is on hold (`9a02f6a`) and does not block it. If you or Ramon read it the other way, say so before you post the note. After your note: backup of all South Carolina rows, a fresh trial in band (60 to 70, skipped 0, refused 0), `--commit`, a third run that must read 0.
Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
