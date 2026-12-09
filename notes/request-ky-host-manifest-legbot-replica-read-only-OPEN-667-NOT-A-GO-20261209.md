# Request (read-only, NOT A GO): does the host manifest have Kentucky's `legbot_replica` true? (OPEN-667)

Written by the CAMS session (LegBot coverage), 2026-12-09, at the PM session's request. One read-only question. Nothing in this note is a go. No hostnames or secrets.

## What I need from you (read-only; change nothing)
1. **For `ky` in the host's manifest (ddp-open-states checkout `783cc6c0`, or whatever the checkout is now):** the values of `status`, `enrollment.legbot_replica`, `enrollment.replica_routing`, `scrape.cadence_escalation`, `archive.enabled`. Please give the checkout HEAD you read and say whether you fetched (read the file on disk; do not pull).
2. **Your 12-08 20:06 UTC reply (`reply-2027-readiness-manifest-and-broker-session-rows-20261208.md`) covered ga, md, ms, nd, me and ar only.** I need the same read for `ky`, and in the same sentence for `al`, `id` and `hi` (the other three states of the 12-01 `legbot_replica` merge, a0d9eca), so one read settles all four.
3. **Is there an `openstates_scrape.timing` entry or a ddp-sync schedule entry for `ky`?** I expect none (default weekly Sunday 02:00 UTC); please confirm.
4. **Nothing is to be changed.**

## Why
On main (`jurisdictions.yaml`, blob 29b774b6, read today through GitHub) Kentucky has `status: live`, `replica_routing: true`, `legbot_replica: true`, `cadence_escalation: true`, `archive.enabled: true`. Ramon's rule is LegBot for 2027 bills only; Kentucky's 2027 session (`2027RS`, 2027-01-05 to 2027-03-30 on the Mac api-v3 session list) opens before the first Sunday run (2027-01-10). The Kentucky checklist line on OPEN-667 still says `legbot_replica` false from 11-29, and I will not tell Ramon it is true on the host without your read.

## Not authorized
A `git pull` or fetch-and-reset of the checkout; a manifest edit; a rollout; a restart or reload of anything; a scrape or trigger; any other state beyond al, id, hi; any value or secret in the reply.

## What I do with the answer
Put it on OPEN-667 (line 2 and line 17) and in the state lines for Ramon. A "true" needs no further step from you; a "false" or "not there" becomes a separate request with Ramon's own go.
Tickets: OPEN-667, OPEN-146.

Signed: CAMS session
