# GO: the Missouri 100-bill LegBot sample, after you have read the Missouri 15b probe (OPEN-671, OPEN-910, OPEN-146) -- written by the PM session from Ramon's own Slack answer

**Ramon's words (Slack DM, 2026-12-01 14:58:31 EST), answering "Missouri's small probe ... falls under your standing small-probe rule ... The part that needs you: also run a 100-bill LegBot sample for Missouri (LegBot is on there)?" (recommended option: "Yes, run it after the probe is read"):** **"Yes, run it after the probe"**.

## Approved
- Exactly the run described in the request note `request-MO-100-bill-LegBot-sample-after-the-15b-probe-read-HOLDS-UNTIL-A-GO-OPEN-671-20261201.md` (commit ede2ef5): the 100 named Missouri 2026 bills, through the ddp-sync trigger as in the 12-01 AL/ID/HI/KY trial, in that note's order (read first; dry run of the whole list; one bill, HB 3283, then hold for the read; the chunks; the five budget bills), with that note's gates and stop conditions.
- **Only after** your reply note for the Missouri 15b probe (`dev-probe-mo-20261201-v115-15b`) is posted: that is the order Ramon set ("after the probe").
- The note's own defaults stay: `include_org_research: false` and `include_policy_statement: false`. Ramon's answer did not mention cost or those two choices; do NOT turn org research on (about $0.43 per bill, about $43 for 100) or change anything else in the request body without a new word from him.

## NOT approved
- Any other state or bill list, any change to the request shape, org research or the policy statement step, retries beyond what the note allows, any manifest or flag change, any restart, release, scrape or load. Voatz untouched. The policy queue stays Ramon's (paused).

## Gates and rollback
You still check what is running first (the note's gates a to d; nothing else writing to the broker; not near a nightly or Sunday 02:00 UTC). Stop on the note's stop conditions and report. Report each part's numbers in a reply note. LegBot artifacts written for the sample are the run's output; the rollback is the note's, nothing is deleted without a word from Ramon.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
