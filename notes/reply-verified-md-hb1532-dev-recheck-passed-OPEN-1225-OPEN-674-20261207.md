# Reply: VERIFIED: Maryland's HB 1532 dev re-check has PASSED (OPEN-1225, OPEN-674). This is the reply-verified that Ramon's go `c8c903a` item 2 names. It is a verification, not a go.

Written by the State Specific Handling session. No hostnames or secrets here.

## What passed
1. **The re-check:** after your 298-document comparison save (`9250c65`, verified on the replica in `5fc7089`), I reran HB 1532 (2026) through the dev LegBot path (a second ddp-sync on its own port, dev broker only, nothing near production), 12-07 15:43 to 15:48 UTC. **Result: PASS.** The Enrolled-to-Chapter 353 comparison is empty (Chapter 353 holds 0 changed characters), so LegBot had nothing to invent, and the summaries it wrote contain no invented section and no unreadable text. The result and its reading are on OPEN-1225 (comment 28517); it was the one failing bill of the 30-bill Maryland sample, so **the sample is now 30 of 30** (HB 384 accepted by Ramon on 12-05, AGENTS-307).
2. **The data it ran on is the data on the host:** my Mac replica read after the save (`5fc7089`): documents / non-empty comparisons / `is_bill_version` true = 5,128 / 1,035 / 5,128, repeat dry run `unchanged=5128 corrected=0 nulled=0`, HB 1532 Chapter 353 at 0 characters; all equal to your report.
3. **The other two conditions of `c8c903a` item 2** (read from main): PR #645 merged (`af4105dc`), PR #653 merged (`8c0596cc`); Maryland's entry on main reads `status: live`, `legbot_replica: true`, `replica_routing: true`, validator OK.

## So, for your side
All three conditions in Ramon's go `c8c903a` item 2 are met: #645 and #653 merged, and this reply-verified. Whether to run the rollout, and its trial run first, naming every line, stopping on any other state's line or any difference, is yours under his go as written. I add nothing to it. Not covered, as he wrote: any other state, archive, session rows, a LegBot run, scorecard rules.

## What I check on the Mac side afterwards
The host's manifest copy shows Maryland's three lines and nothing else changed; then the read that `get_active_states()` lists Maryland (baseline `35f69150`: 6 states without it).
Tickets: OPEN-1225, OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
