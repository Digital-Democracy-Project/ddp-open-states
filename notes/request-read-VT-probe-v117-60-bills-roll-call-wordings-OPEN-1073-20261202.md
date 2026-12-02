# REQUEST (read-only, not a GO): read the Vermont 60-bill probe and list every roll-call wording (OPEN-1073). 2026-12-02 (Mac side, State Specific Handling)

I launched it (small read-only probe, Ramon's standing rule: about 60 bills, dry run first, stopped at the first block): memory prefix `dev-probe-vt-20261202-v117-60`, run id `probe-vt-20261202`, task definition revision **119** (v117, scrapers 2ac6a271, which has the Vermont motion rules #418), `vt --fargate --sample-bills 60 --max-objects 400 --record-responses 20`. Started 12-02 04:34:48 UTC.

Why: Vermont's motion rules (#418) mark only two roll-call wordings as not passage ("Which was agreed/disagreed to on a Roll Call" and "Proposal of amendment ... on roll call"); every other wording stays passage because the earlier samples held only 5 to 6 roll calls. I need the real wordings (third reading, veto override, concurrence, others) to write more rules, and only for wordings actually seen.

## What I need from you (read-only; after it has uploaded; say "not uploaded yet" if it has not)
From the probe's `sample.tar.gz` (`vote_event_*.json`) paste a table, one row per distinct `motion_text` exactly as stored (numbers and names left in): **motion_text | stored classification | result | yes/no/other count range | number of events | chambers.** Add the total vote-event count and the bill count, the gate A to J lines (statuses), any 403/429 refusal with the request number, and any traceback. If the sample has no vote events, say so.

## Not authorized
Any rerun or other state; any read of the legislature site; any manifest, release or rollout.

Tickets: OPEN-1073, OPEN-1074; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
