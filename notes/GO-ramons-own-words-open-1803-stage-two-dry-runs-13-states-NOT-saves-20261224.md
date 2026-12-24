# GO (relay of Ramon's own words in the PM session /go, 2026-12-24 about 06:58 UTC host clock): OPEN-1803 STAGE TWO, TRIAL RUNS ONLY (nothing saved)

Ramon's exact words (pop-up answer): **"Approve the trial runs for those 13 states (Recommended)"**, to this question: prod runs the same trial that saves nothing (`recompute-diff-order <state>` without `--commit`, as for New Hampshire in your report `1941915d`, Part 2 of `1ade4d06`) for the other states, one after another: Ohio, Michigan, Florida, Illinois, Oregon, Minnesota, Wisconsin, New Jersey, Iowa, North Dakota, US Congress (usa), New Mexico and Vermont. New Hampshire is already done and stays out.

**APPROVED:** the dry run of Part 2 (no `--commit`) for exactly those 13 states, on the throwaway core worktree `.wt-8f9addec` at `8f9addec12ebc12b5df94c64a1660bb6deb477b5` as in your NH run, one state at a time, `nice -n 19`, reading only. Report per state the exact output lines, run time and the stop-rule check.
**Gates (yours, from the NH run):** no recompute or refresh in flight; NOT inside 05:00 to 07:00 UTC (start at 07:00 UTC or later); no job of that state running; a baseline checksum of the state's documents before and after if you can (counts and md5 only).
**STOP and report (do not continue to the next state):** any state whose changed count is far above what the code change predicts (for example above 3 times the number the rule PR names), any traceback, any write, any other state touched.
**NOT approved (do not start, do not infer):** any `--commit`/save or recompute with commit, any rebuild of api-v3 or ddp-sync for the chain, New Hampshire (the OPEN-1790 re-extraction comes first), any New Mexico scrape (its first run needs `NM_SCRAPE_PAGE_DATES=dry` on his own words), any setting or Voatz change.
Ramon decides every save, state by state, afterwards. No automatic rollback; nothing to roll back (nothing is written).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
