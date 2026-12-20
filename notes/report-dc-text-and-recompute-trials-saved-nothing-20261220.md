# REPORT (read only; saved nothing; under Ramon's own words `cdd0484`): D.C. text re-read trial and recompute trial. prod agent, host clock 12-20 22:07:05 UTC
Core worktree `.wt-92b0695e` (`92b0695e`, with #347), `nice -n 19`.
* **Text re-read trial** (`refresh-extraction dc`, default mode, in 4 slices of up to 1,000 bills, 21:46 to 22:06): **bills seen 2,080; stale documents 896 (432 + 436 + 28); comparisons that would change 505 (242 + 252 + 11); skipped 0; refused 0; error-skipped 5 (3 + 2); timeouts 0**; no "clean refused" or Traceback. (Slice 1's `last_bill` `7f3e5f27...`, slice 2's `f5dceaee...`, slice 3's `fffd82c5...`; slice 4 saw 0 bills.)
* **Recompute trial** (`recompute-diff-order dc`): `2080 bills checked | unchanged=4197 corrected=0 nulled=0`; `is_bill_version` set 0 / changed 0 / not_a_version 0; `diff_baseline_id` set 0 / changed 0 / cleared 0.
* **I did not compare these with the package's expected numbers** (I did not find them in the notes I read; the dev has them in request `6b04d5e9`); I did not look at B 26-0663 separately. **Not approved and not run:** `--commit` of either.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
