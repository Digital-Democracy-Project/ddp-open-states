# Request: is there a Voatz organization id for Maine? Read-only, yes or no. NOT A GO (OPEN-672)

**This is for Ramon's next go. No go has been given. Do nothing until a `go-` note names this file.**

## What I need from you

1. Once Ramon's go note names this request: check, read-only, whether Maine has a Voatz organization id set up in production. Answer **presence only: yes or no** (and, if you can tell, whether it is stored per state or shared). **Never print any id, token or secret value, and never print the length or a partial value.**
2. Reply with one `reply-` note on this branch with the yes/no and the route you used to check (a command or setting name is fine, no values).
3. If the check cannot be done read-only, stop and say so; do not work around it.

## Why

A state without a Voatz organization id gets no automatic polls (BROKER-619). Maine goes live without the broker scorecard steps until a poll first tracks a Maine bill (Ramon 2026-12-07, "Yes, drop them for now (Recommended)", same as Ohio). Knowing whether Maine can get an automatic poll at all tells us when that will happen. Tickets: OPEN-672 (Maine go-live), BROKER-619, BROKER-483.

## Not authorized

- Any write to production, any database, AWS or Secrets Manager change.
- Printing, copying or logging any organization id, token or secret value.
- Creating or changing an organization id, creating or tracking a poll, or turning on automatic polls.
- Any other state, `all`, a refresh, a scrape, a restart, a deploy, a manifest rollout.
- Maine relabel Part 3 (the apply of the 15-row list): it has its own separate go and is not part of this request.
- Any broker-side scorecard step (`backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards`).

## What I check on the Mac side afterwards

I read your reply, record the yes/no on OPEN-672 and in the plan, and change nothing else.
