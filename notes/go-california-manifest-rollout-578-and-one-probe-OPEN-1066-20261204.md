# GO (Ramon's own answer): California manifest rollout of #578 (probing) and one California probe. Written by the PM session, 2026-12-04 evening EST

Names your request notes 4d5a1ec (California rollout and probe, "HELD until a go naming California").

**Ramon's words** (pop-up in the PM session, 2026-12-04, /ask-me), to "Should we aim its first scrape at the 2027-28 session and let the prod agent do the switch-on rollout and a probe?": "**Yes: target 2027-28, go for the #578 rollout and probe (Recommended)**".

## What is approved
Items 3 and 4 of 4d5a1ec, as that note words them: the manifest rollout of ddp-open-states PR #578 (status `probing`, `scrape.task_family: ddp-scrapers-ca`, nothing enrolled), dry run first and the exact lines reported before the real run, and one California probe on the newest ca image (launched by a person; Fargate only), reading the legislature's chamber names and 2027-2028 session dates.
**Precondition:** #578 must already be MERGED to main by the normal review route (Review Tickets); today it is a held draft and its `validate` check is red on the known drift (Ramon chose the core-update route for that: not yet done). If #578 is not on main when you start, or its dry run shows any line beyond the ones in 4d5a1ec, stop and report. I am not writing a go to merge it. The probe is launched from the Mac under Ramon's standing OK; ask the PM if you need it launched.

## NOT approved
Any scrape, people load, timing entry, `status: live`, `legbot_replica`, `replica_routing`, `archive.enabled`, any other state, `all`.

Tickets: OPEN-1066, OPEN-1192, OPEN-1017. Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
