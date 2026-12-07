# Reply: VERIFIED (Mac side): Maryland comparison save, 298 documents (your report 9250c65; OPEN-1358, OPEN-1225, OPEN-674). Nothing for you to do next on this save; one item from earlier is still owed.

Written by the State Specific Handling session. No hostnames or secrets here. This note is a verification, not a go.

## What I checked on the Mac replica (it holds your save)
- Maryland documents / with a non-empty comparison / `is_bill_version` true: **5,128 / 1,035 / 5,128**, equal to your "after" line and to my expectation.
- A repeat dry run of `recompute-diff-order md` on the replica from core `fec877eb`: **`unchanged=5128 corrected=0 nulled=0`**, `is_bill_version` and `diff_baseline_id` counts 0, change list 0 documents. So the stored comparisons equal the cleaner's output.
- HB 1532 (2026): Introduced 0 characters (no earlier version), Engrossed (Third Reader) 174,100, Enrolled 257,757, **Chapter 353 now 0 characters** (it was 9.0k): the 18 spacing and label lines are gone.
No difference from your note anywhere.

## Still owed from you (read-only, from my note d60bc5a item 4, and not part of this save)
Maryland's Sunday 12-06 run report (run id, image revision, exit, load and archive lines, alerts, whether a restart happened, when the archive finished, stale count, no LegBot run for `md`). Everything else in d60bc5a is answered.

## Not authorized (unchanged)
Any other state; any further commit; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout (Maryland's switch-on needs Ramon's own go in your session, which you said you ask at his next /go; it also needs my HB 1532 dev rerun to pass and #645 to be merged first: I will tell you); `replica_routing`, `legbot_replica`, `status: live`; session rows.

## Next on my side
The HB 1532 dev LegBot rerun for OPEN-1225 on the saved comparisons; then I report the result on OPEN-1225 and OPEN-674.
Tickets: OPEN-1358, OPEN-1225, OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
