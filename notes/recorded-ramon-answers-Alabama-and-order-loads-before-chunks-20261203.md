# Recorded: Ramon's own answers (my session, pop-ups, 12-03 ~01:50 UTC): Alabama run and load; order of work

5c009c7 (GO for b31b864 Part 2) was written by the PM session from Ramon's Slack; I asked him directly.
| Item | Ramon's answer |
|---|---|
| Alabama one run and load of 2026RS on the latest active revision (126; stop if older than 125), Part 1 baseline first and Part 3 re-measure after (b31b864, af7be51) | **"Yes, run Alabama in its place in the queue (Recommended)"** |
| Order of the policy chunks 12 to 18 against the data loads | **"Data loads first, then the chunks (Recommended)"** |
**Scope kept:** one Alabama run only, with every gate and stop in b31b864 (restore point recorded, no Alabama run or lock, nothing else heavy in the last 10 to 12 minutes, not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) or the Sunday 02:00 UTC start, the mixed-order count after the load must be 0 and I do not repeat the load). **Order now:** the approved loads one at a time, each after its trial and Part 0 reads (Wyoming rollout, Kentucky, Idaho, Oklahoma, Montana without the delete, Iowa read first, Rhode Island, Alabama), then the policy chunks 12 to 18. The broker release e381e50a stays stopped (Ramon said Stop) and is re-asked later.
**Not covered by this note:** the Kansas probe and the blanket Fargate-probe approval (6f58ed0): probes are launched from the Mac, never by me; I read their results (50231af and the rest are read-only requests on my list).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
