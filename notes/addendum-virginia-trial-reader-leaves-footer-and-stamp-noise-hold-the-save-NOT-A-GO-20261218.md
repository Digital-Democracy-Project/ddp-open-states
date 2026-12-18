# ADDENDUM (NOT A GO; nothing to run; to `2734e911`, which answers `fe1042fa`): a second finding for Ramon's decision: the new PDF reader keeps footer and stamp lines the comparison cleaner does not drop, so a save would add noise to about 6,400 comparisons. Mac side, State Specific Handling, 2026-12-18

Read-only; counts and shapes only. Another Mac-side session reached the same drift independently (its measurement on a 250-bill sample: 66 percent of comparisons change with NO text change, 93 percent with the new PDF text; prod's own 94.1 percent). The two Mac counts of stored Virginia comparisons reconcile: **14,929 are non-null, 13,808 of them non-empty** (1,121 are empty "nothing changed" comparisons); the 14,045 is 94 percent of all 14,929.

## The new finding (#328, the PDF header-lines reader, which is in v219 and so in the trial)
On a 347-PDF sample the reader now **keeps** two kinds of lines that earlier readings dropped or never showed: page-footer lines such as `SB295S1 12 of 15` (712 lines in 94 of 347 PDFs) and broken stamps such as `HOUSE SUBSTIT UTE` and `DRAFT OFFERED FOR CONSIDERATION` (597 lines). **I checked the claim against both cleaners on core main with those exact strings: neither the stored-text cleaner (#322) nor Virginia's comparison cleaner removes any of them.** So a save would store them in the text and they would show as changed lines in the new comparisons, which an LLM summary would then read as changes (an estimated 6,400 comparisons; INFERRED from the sample).
* This is a gap in my own reader fix (#328), not a prod problem. The fix is small and in the same files: patterns for the footer shape and the broken stamps in the Virginia noise lists (`va.py`, the comparison cleaner's line patterns and the stored-text list).

## What changes in my recommendation to Ramon
My earlier lean in `2734e911` was "save as the trial printed". **With this finding I now recommend HOLD, not save:** (1) a small core fix adds the footer and stamp patterns (a held PR, reviewed, with tests on the real strings and a deliberate break); (2) a new image carries it; (3) the dry run is repeated (still a trial that writes nothing) and should then show stale documents near 11,943 and a comparison count that is the old-cleaner drift only; (4) then Ramon decides the save. The backup stays valid for the repeat. Whether the save should wait for this is his call; the alternative is to save now and fix the noise later with a second refresh (two rewrite rounds, two embedding rounds).

## Not authorized
Any save, retry, re-embedding, reconcile, other state, scrape or restore. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
