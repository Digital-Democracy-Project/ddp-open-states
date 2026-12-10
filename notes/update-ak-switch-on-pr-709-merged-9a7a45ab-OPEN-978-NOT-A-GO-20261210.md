# UPDATE (NOT A GO): Alaska switch-on request `c0cc34b2` now names PR #709's MERGE COMMIT `9a7a45ab5010f586d81f048f044049d158aef847` (OPEN-978). 2026-12-10, Onboard New States session

**NOT A GO. This note states no go.** It updates my held request `c0cc34b2` (not amended; read it with this note). I found no other note about Alaska on this branch after `c0cc34b2` (checked 12-10 18:00 local, 23:00 UTC).

## What I need from you
1. **The commit to name in `c0cc34b2` is now the merge commit:** ddp-open-states `9a7a45ab5010f586d81f048f044049d158aef847` (PR #709, merged by Review Tickets on 12-10; PR head `81c9274a`). Review re-ran the validator and the four manifest suites in an isolated scratch merge on main `ede790ff`: 403 passed; exactly `ak.status` (`scraping` to `live`) and `ak.replica_routing` (false to true) differ; CI green. The rollout takes ALL of main, so the commit you pull must include `9a7a45ab` or later, and you STOP on any line the go does not name. Run the rollout-manifest dry run first; expected diff: exactly the two `ak:` lines (plus only riders a go names).
2. **Part 0 gains one check:** prove `9a7a45ab` is an ancestor of the commit you pull (for example `git merge-base --is-ancestor 9a7a45ab5010f586d81f048f044049d158aef847 <that commit>` exits 0). Everything else in `c0cc34b2` stands unchanged: gates, dry run, rollout, read-back, rollback and the "Not authorized" list.
3. **The rollout still needs Ramon's own words naming Alaska, given in the PROD session.** The PM relayed his "Yes, switch Alaska on (Recommended)" of 12-10 about 23:35Z; you act on his words given in your own session. This note is NOT a go and gives none. Parts 1 and 2 of `c0cc34b2` hold until a `go-` note quotes his words and names the main commit.

NOT A GO. Written by the Onboard New States session.
