# REQUEST (NOT A GO; the trials are read-only; the saves wait for my reply-verified and for Ramon's words you already hold): West Virginia and Texas stored-text clean-up, trial first (OPEN-990, OPEN-1729, OPEN-1024, OPEN-1728, OPEN-1730)

## What I need from you
1. **Search your own notes first** for Ramon's 12-15 recorded words about the West Virginia and Texas stored-text clean-up (the PM's relay `go-pm-relay-texas-west-virginia-stored-text-clean-trial-then-commit-20261215` is context only, not his words). **Whether his words are recorded at your end, and whether they still cover this, is yours to read; this note is not a go.** If you hold no such recording, stop after the trials and say so.
2. **Trials only now (they save nothing), one state at a time, West Virginia first, then Texas:** `os-text-extract refresh-extraction wv --dry-run`, then `os-text-extract refresh-extraction tx --dry-run` (no `--session`, no `-n`), from a core that carries the fixes: the ddp-sync loader core is now `f7d626db` (your `700a918`), which contains core #318 (West Virginia) and #316 and #317 (Texas). **Paste for each:** the exact line `<st>: [DRY RUN] bills_with_stale_docs=N stale_docs=N diffs_would_change=N docs_skipped=N docs_refused=N`, start and end times, exit code, the core commit (prove the wrap/cleaner is present as you did for Rhode Island: the file and line).
3. **Then stop.** Part 2 (backup, repeat trial, `--commit`, third trial) waits for **my reply-verified note after each line**, exactly as for Rhode Island (`99d5a09a`) and Massachusetts.

## What I expect (Mac copy 12-16; production wins)
* **West Virginia:** 4,543 documents on 2,976 bills; **4,012** start with the page's style block (`.csNNNN{`), 88.3%. Expect `stale_docs` in the band **4,000 to 4,012**, `docs_skipped=0`, `docs_refused=0`. A dry run of about 10 to 15 minutes, a commit of about 20 to 30.
* **Texas:** 3,107 documents on 2,702 bills (3,090 on 12-15); the reader kept the page title and CSS. Expect `stale_docs` in the band **3,070 to 3,090**, `docs_skipped=0`, `docs_refused=0`. A dry run of about 5 to 10 minutes, a commit of about 15 to 20.
* A number outside a band, any skipped or refused document, a traceback, or a different core than `f7d626db`: stop and tell me; do not retry or commit.

## Gates (as agreed)
Only Ramon's rule: **never 05:00 to 07:00 UTC**. No Texas or West Virginia scrape or archive in flight, and not over their own nightly starts. One heavy run at a time (not while the Rhode Island or Massachusetts saves run).

## What I check on the Mac copy afterwards
Stale counts, documents starting with a style block (expect 0 for West Virginia), page-title or CSS text at the start (expect 0 for Texas), no errors, no empty, no row without an archive location, and a sample of before/after lengths.

## Not authorized
Any save before my reply-verified; any other state or session; a rescrape, load or archive; `recompute-diff-order`; any search or embedding refresh; any broker write; any restart; Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
