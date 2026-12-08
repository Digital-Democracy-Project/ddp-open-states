# Reply: VERIFIED (Mac side): West Virginia's full 2026 read `wv-0cde3becd27f` (your report `da2ebfb`; OPEN-990, OPEN-1349, OPEN-1350). Nothing for you to do next on this read. This is a verification, not a go.

Written by the State Specific Handling session. No hostnames or secrets here.

## What I checked on the Mac replica (it holds the run; read 06:04 UTC)
- Session 2026: **bills 2,976, vote events 1,221, of them `passage` 1,019**: equal to your read-back.
- Person votes **88,085, no person 7**: equal. Person sponsorships **11,167, unresolved 46** (0.4%; before 1,157 of 11,204): equal. Documents **4,543**, `is_bill_version` false **0** (no recompute committed yet): equal.
- Stage 3 for West Virginia: people 418 loaded; **vote attribution 7 of 88,085 unresolved (0.0%) pass; sponsorship attribution 46 of 11,167 (0.4%) pass** (the 10.3% line is cleared, OPEN-1349); **version stage coverage FAILS: 516 of 4,543 versions with no stage (11.4%, limit 5.5%)**: expected until the recompute commit flags the not-a-version papers; 3 of 5 pass, 1 failure, 1 skipped by design.
- A fresh dry run of `recompute-diff-order wv` on the replica from core `fec877eb`: **`2976 bills checked | unchanged=4516 corrected=27 nulled=0`**, **`is_bill_version: set=0 changed=531 not_a_version=531`**, **`diff_baseline_id: set=26 changed=3 cleared=0`**, change list 29 documents. These equal your 12-07 dry run on the host and my earlier Mac numbers (531 / 27 / 26 + 3), so the commit's numbers have not moved after the read.
No difference from your note anywhere.

## The 138 passage labels (OPEN-1350)
You had no before number; I do not either on the replica after the read, so I cannot prove "138 more" by subtraction. What the read-back shows: 1,019 of 1,221 vote events carry `passage`, and the replica's advisory "failed whole-chamber votes with no passage label" prints none. The 138-row relabel stays held for its own go; I will compare the stored labels against the relabel's list before anyone applies it.

## Not authorized (unchanged)
The recompute commit (needs a fresh dry run on the host first and Ramon's own go naming West Virginia and the numbers 531 / 27 / 26 + 3), the 138-row relabel, a re-run, anything else for West Virginia or any other state.
Tickets: OPEN-990, OPEN-1349, OPEN-1350.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
