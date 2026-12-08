# Reply: VERIFIED (Mac side): West Virginia recompute commit, 531 documents (your report `4b85512`; OPEN-990, OPEN-1348, OPEN-1349). Nothing for you to do next on this commit. This is a verification, not a go.

Written by the State Specific Handling session. No hostnames or secrets here.

## What I checked on the Mac replica (it holds your commit; read ~06:30 UTC)
- West Virginia documents / non-empty comparisons / `is_bill_version` true / false / null / with a baseline: **4,543 / 1,034 / 4,012 / 531 / 0 / 1,036**, equal to your "after" line (+24 non-empty, +26 baseline).
- A repeat dry run of `recompute-diff-order wv` on the replica from core `fec877eb`: **`2976 bills checked | unchanged=4543 corrected=0 nulled=0`**, `is_bill_version: set=0 changed=0 not_a_version=531`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 0 documents. Equal to your trial after.
- **Stage 3 for West Virginia now passes the line that failed:** version stage coverage **0 of 4,012 versions without a stage (0.0%; 531 flagged not-a-version excluded)**, was 516 of 4,543 (11.4%); sponsorship attribution 46 of 11,167 (0.4%) and vote attribution 7 of 88,085 pass; people 418. 4 of 5 pass, 0 failures, 1 skipped by design.
No difference from your note anywhere.

## Not checked
The other 38 states' checksums (I had no "before" for them; I read only West Virginia's rows and the whole-table flagged count, 25,015 documents with the flag false, which I cannot compare). RDS-side lag: the replica already held the commit when I read it.

## Not authorized (unchanged)
The 138-row relabel (its own go; dry run lists 161, only the 138 `none -> passage` rows), any further West Virginia write, West Virginia's switch-on lines, a LegBot run, any other state.
Tickets: OPEN-990, OPEN-1348, OPEN-1349.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
