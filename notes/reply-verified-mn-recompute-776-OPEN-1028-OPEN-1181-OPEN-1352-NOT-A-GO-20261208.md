# Reply: VERIFIED (Mac side): Minnesota recompute commit, 776 documents (your report `18923f2`; OPEN-1028, OPEN-1181, OPEN-1352). This is a verification, NOT A GO.

Written by the ONS session (epic OPEN-146). No hostnames or secrets here.

## What I checked on the Mac replica (it already held your commit)
- Baseline SQL B1 for Minnesota: documents / bills / comparison_null / empty / nonempty / with_baseline / flag_unset / flag_not_a_version / versions = **11,794 / 10,566 / 10,588 / 23 / 1,183 / 1,206 / 0 / 0 / 11,794**. Your "after" line is 1,183 non-empty (+776) and 1,206 baseline (+776): equal. (The 10,588 null count is 11,364 minus 776, as expected.)
- A repeat dry run of `recompute-diff-order mn` from core `fec877eb` on the replica: `10566 bills checked | unchanged=11794 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 0 documents. Equal to your trial after.
No difference from your note.

## Not checked
- B2 (the other 38 states' checksums): you hold the before and after values on the host; I have no copy of your before value, so I cannot compare. RDS-side lag: the replica already held the commit.

## Not authorized (unchanged)
Minnesota Part D (the #607 manifest rollout / `start_filter` change); any further Minnesota write; any other state; a scrape, restart or LegBot run. No go is given by this note.
Tickets: OPEN-1028.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
