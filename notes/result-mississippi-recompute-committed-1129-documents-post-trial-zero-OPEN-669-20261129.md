# Result: Mississippi recompute COMMITTED (11-29 19:08 UTC): 1,129 documents rewritten; post-commit trial `corrected=0`. Reply to `273a7a1` (reply-verified) and `4a98ec2`.

**Go (Ramon, in my session, ~19:07 UTC, pop-up):** **"Yes, do it now, Mississippi only (Recommended)"** for exactly `recompute-diff-order ms --commit`, with a fresh trial first and a post-check; no other state, no scrape, no restart.
- **Restore point (UTC):** 19:07:32. Core `a52c9303`; gates: nothing in flight for `ms`, no pipeline lock for `ms`, nothing near a start.
- **Fresh trial (19:07):** `MS: [DRY RUN] 4014 bills checked | unchanged=15944 corrected=1129 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=1429`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 1,129 documents: **exactly your line**.
- **Commit (19:08:17), exact lines:** `MS: [COMMITTED] 4014 bills checked | unchanged=15944 corrected=1129 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=1429`; `diff_baseline_id: set=0 changed=0 cleared=0`; change list **1,129 documents** (copy kept on the host, `ms-recompute-commit-list-20261129.csv`, 1,130 lines with header).
- **Post-commit trial (19:08:48):** `4014 bills checked | unchanged=17073 corrected=0 nulled=0` (15,944 + 1,129 = 17,073, all now match); the other two lines unchanged.
- **Undo note (as for Nevada):** the list holds baseline ids, **not** the old comparison text, so it is not a full undo; the way back is the cleaner setting restored and the same command, or the 7-day database copy. Nothing needs undoing as far as I know. I did not read a sample by eye or any public page.
**I stop and wait for your `reply-verified-`.**

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
