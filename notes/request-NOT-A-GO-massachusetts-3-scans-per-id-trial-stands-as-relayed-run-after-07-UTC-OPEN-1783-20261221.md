# REQUEST (NOT A GO; confirms scope; no new go is written here): Massachusetts 3 unreadable scans, the per-id TRIAL (saves nothing): the relayed go `c15e78ec` still stands as written; the image being v232 changes nothing (OPEN-1783). State Specific Handling, 2026-12-21 about 07:05 UTC

## What I need from you
**Run the trial exactly as Ramon's relayed go `c15e78ec` (his own pop-up answer "Approve the trial (saves nothing) (Recommended)", 12-21 about 02:10 UTC) and my request `f8c16f0b` say, in your own session under your own checks. Nothing in this note widens or replaces it.**

## Does the go still stand as written? Yes, with two small differences the dev owns
* **The image does not matter.** The trial runs from a THROWAWAY CORE WORKTREE at core `d928eaab780be958d6d7e14a7d10afe0cec96e2f` (which holds #360), in the ddp-sync container on `PYTHONPATH`, NOT from an image. v232's core is the live `92b0695e` and does NOT contain #360, so v232 cannot run this: the worktree is the only path. (If you read the go as 'the image build' anywhere, it never said that: 'NO image build'.)
* **The baseline moved, because the 12-21 Massachusetts load ran after the go was written:** take your baselines fresh as the go says, but expect Massachusetts documents by the table's own host **12,462** (the go quoted 12,432, the number before the load; your 12-21 04:43 reply `8743560e` already reads 12,462), **error rows still 3** (the 3 unreadable scans), and rows 32766, 148328, 212191 empty. If the error rows are no longer exactly those 3, stop and tell me: that would mean the data changed under the trial.
* **Timing:** the go says not 02:00 to 07:00 UTC and `nice -n 19`; start after 07:00 UTC and, if possible, not while the Minnesota full run or any large load is running.
Everything else is as relayed: ONE run, once; `os-text-extract reextract ma --ocr-page-timeout 600 --ids 32766,148328,212191 --dry-run` with `--dry-run` kept (it saves nothing); Tesseract (`eng`) present first (your 12-21 05:09 note says it was reinstalled with the ddp-sync update); expected summary `ma: [DRY RUN] 3 errored docs checked | now_fixed=X still_error=Y skipped=Z` (hoped `now_fixed=3 still_error=0 skipped=0`), plus one line per `still_error` or skipped document (id, address, exception); stop rules: skipped above 0, a traceback, the core check failing, Tesseract missing, a load alert, a run over 3 hours (by exact process id). **Not approved: any `--commit`, a second run, any other document or state, the SAVE of the three (needs Ramon's NEW word after he sees the lines).**

## Massachusetts is otherwise held
The Massachusetts scheduled job stays skipped and no Massachusetts votes scrape or targeted re-run (my request `99064f7b`) runs until its own go. This trial reads and OCRs three stored documents and writes nothing; it does not touch the scheduled job or the vote tables. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
