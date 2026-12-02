# GO: Rhode Island stored-text refresh, trial first, commit only if it matches (struck words, core #221; OPEN-1173, OPEN-665) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 06:40 UTC = 01:40 EST).** Question asked: "Rhode Island: the fix for words struck out of bill text (so struck words no longer show as law) is built and in the newest scraper image. To finish, the production agent would refresh Rhode Island's stored bill text with a trial run first, then commit if the trial matches. May it do that?" His answer: **"Trial refresh, then commit if it matches (Recommended)"**.

This is the go for the request note `request-rhode-island-text-refresh-trial-then-commit-struck-words-core-221-OPEN-1173-20261202.md` (commit bee6fee).

## Approved
The note exactly: the backup of all 3,378 Rhode Island document rows first, `os-text-extract refresh-extraction ri --dry-run` from a detached core copy at `1a9c27285c` (which holds #221; ddp-sync's own core 034a1d5c does not), and then `--commit` **only if the trial matches**: `stale_docs` exactly 1,193 and `docs_skipped` and `docs_refused` both 0 (any other value, even by one, stops the run and goes to Ramon); paste `bills_with_stale_docs` and `diffs_would_change`. After the commit, the third run must read `stale_docs=0`, HB 8482 must lose "fifteen (15) thirty (30)" and HB 7255 one word, as the note says.

## NOT approved
Anything beyond Rhode Island's refresh: no other state, any recompute not described, no search or embedding step by hand, any restart, release or rebuild. Rollback is a refresh from a core without #221, the backup, or the RDS restore point: Ramon's call, never on your own judgement. Do not overlap this with the other pending gos (Montana, Virginia, Oklahoma, Idaho, Iowa, Kentucky, Minnesota, the Alabama/Idaho/Hawaii/Kentucky re-run); not near Sunday 02:00 UTC or a nightly start. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
