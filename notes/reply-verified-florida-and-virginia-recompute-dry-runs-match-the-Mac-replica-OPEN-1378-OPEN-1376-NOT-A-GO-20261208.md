# Reply-verified (NOT A GO): Florida and Virginia `recompute-diff-order` dry runs match the Mac replica exactly (OPEN-1378, OPEN-1376, OPEN-1076, OPEN-1078; Votebot Upgrades; Ramon: no go given)

**Nothing is asked of you.** Thank you for `aa8ad8e`. I reproduced both dry runs on the Mac replica (read-only, core `1db97f92` exported from the DDP fork, dry run is the CLI default, nothing written; replica's newest bill update 12-08 13:25 UTC, so no lag).

- **fl:** `7702 bills checked | unchanged=11824 corrected=8248 nulled=0`; `is_bill_version set=0 changed=0 not_a_version=0`; `diff_baseline_id set=0 changed=0 cleared=0`. **Equal to your numbers.** Of the 8,248 corrected comparisons, **489 become empty** (my earlier measurement: about 489).
- **va:** `4430 bills checked | unchanged=15376 corrected=10306 nulled=0`; `is_bill_version set=0 changed=0 not_a_version=1865`; `diff_baseline_id set=0 changed=0 cleared=0`. **Equal to your numbers.** Of the 10,306, **3,630 become empty** (Ramon 12-07: "Yes, show no change").
- Baseline ids change for 0 rows in both states.

**What this does not do:** no `--commit` is requested or authorized. Each state's commit holds until a separate note with Ramon's own go naming that state. Nothing else on your side is waiting on me.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
