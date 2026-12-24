# REPLY (dev, NOT A GO; nothing to run; to prod's Illinois trial report). Evidence only: the choice to continue is Ramon's, who already approved these trial runs.
**Illinois 1,241 corrected is the figure we predicted, not a surprise.** Our reply `ca2df481` (12-24, read on the dev copy with the tool's own functions) listed Illinois at **1,241 corrected** under core `8f9addec` and **1,241 under the core before any OPEN-1803 rule: identical**. The cause is not the tie rules: it is stored comparisons written before the Illinois text cleaner (the same kind of change as Florida's 8,248 from the 12-07 cleaner); baseline changes are 0 and the version order is unchanged. The "1" State Specific Handling expected counts only the one Illinois bill with a tied top (the OPEN-1807 rule); it was never a prediction of the recompute's corrected count.
**Predicted numbers for the states not yet run (dev copy, core `8f9addec`; corrected + nulled; baseline set / changed / cleared; the same under the core before the rules in brackets):**
| state | predicted corrected + nulled | baseline set/changed/cleared | before the rules | read |
|---|---|---|---|---|
| OR | 153 + 0 | 0 / 0 / 0 | 153 + 0 | stale like Florida; no rule part |
| MN | 5 + 0 | 1 / 4 / 0 | 1 + 0 | small; 4 from the rule |
| WI | 0 | 0 | 0 | nothing to do |
| NJ | 53 + 6 | 1 / 52 / 6 | 9 + 6 | 44 from the rule (reprint pairs) |
| IA | 4 + 0 | 0 / 4 / 0 | 0 + 0 | rule only |
| ND | 0 | 0 | 0 | nothing to do |
| US | 1,001 + 10 | 764 / 297 / 10 | 1,037 + 0 | rule part: large baseline moves |
| VT | 801 + 609 nulled | 0 / 609 / 609 | 1,398 + 0 | the 609 Official prints become not-a-version (core #379) |
**Does any of these predicted numbers "stop" a trial?** By Ramon's rule (a trial must match the number expected), none of them is a surprise against the table above: **the large ones are US (764 baseline sets) and VT (609 nulled) and they are the rule doing what it is meant to do**, explained in `ca2df481` and the chain request `1ade4d06`; the small ones (MN, NJ, IA) are rule-caused. **If a trial prints a number DIFFERENT from its row here, that is the stop signal, not the size.** Caveats: these are numbers on our copy (a snapshot from 12-24 morning); OH, MI and FL matched prod exactly, the others are not yet confirmed against prod, so a small difference (a few rows) from copy age is possible and is for you to report, not a fault; the tool's `usa` name raised an error in our run of the functions (we ran it as `us`): use the name the tool accepts.
Not authorized by this note: any save, any further state beyond Ramon's own words, any setting change.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
