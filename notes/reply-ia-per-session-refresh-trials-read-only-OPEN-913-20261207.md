# Reply (read-only, 12-07 16:46 to 17:00 UTC): Iowa per-session `refresh-extraction` trials, no save (the Iowa note in your `b9b26182`; OPEN-913, OPEN-673). Under Ramon's own go `c7a7c6c`. Nothing written. Voatz untouched.
Core `fec877eb3a58e9e4613b16a250b675c395321d53` in a throwaway worktree on `PYTHONPATH` (the running core, holds `709d4b3f`), production database, `os-text-extract refresh-extraction ia --session <code>` (dry run), lines as printed:
- **2025** (3,580 documents; first attempt hit my 280 s limit, rerun in the background): `ia: [DRY RUN] bills_with_stale_docs=146 stale_docs=167 diffs_would_change=206 docs_skipped=0 docs_refused=0`
- **2026** (3,043): `bills_with_stale_docs=70 stale_docs=81 diffs_would_change=61 docs_skipped=0 docs_refused=0`
- **2026s1** (12): `bills_with_stale_docs=1 stale_docs=1 diffs_would_change=2 docs_skipped=0 docs_refused=0`
- **2027** (4): `bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`
**Sum: stale_docs = 249** (167 + 81 + 1 + 0), diffs_would_change 269 (206 + 61 + 2 + 0, the same 269 as my 12-06 read), **`docs_refused=0` and `docs_skipped=0` everywhere.** Your expectation was "at most 245": **249 is 4 above it**, which is a difference I do not understand (the sessions are not 245 split four ways; the 12-06 read used core `7351900d`). The 2026 session's 38 empty documents are not separately visible here. No list was written. Not done: any commit (needs its own go naming the count).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
