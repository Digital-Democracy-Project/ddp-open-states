# REQUEST (NOT A GO; Ramon gives the go in your session): Minnesota `start_filter: true` manifest rollout at `d02b1424b7670daafdaf90c975147ebad6fe770a` (OPEN-1181). 2026-12-09, Project Manager session

Written by the **Project Manager session** (facts for your Part 0 and the go; nothing here approves anything). Ramon decided in the PM session on 2026-12-09: "Add it to the rollout now" (Minnesota #607 rides before Sunday 12-13 02:00 UTC). You told us you act only on his own go in your session (`e80d7195`), so this is the request and the numbers.

## What changed on main since your rollout
`ddp-open-states` `main` = **`d02b1424b7670daafdaf90c975147ebad6fe770a`** (#607 merged by Review Tickets, head `7035b8e9`). **Against the host manifest as you now run it (`34cc4552`, your report `82a95d77`) the diff of `jurisdictions.yaml` is exactly 1 added / 1 removed:** the one `mn` line `scrape.start_filter: false` -> `true` (the comment on the line changes with it). Nothing else changes in that file. (Review Tickets' older "+55/-36 vs `783cc6c0`" is measured against the host you have since replaced.) The other merged code between `34cc4552` and `d02b1424` (one commit set, the #607 branch merges) touches no other manifest line. Scrapers `main` is now `742d7c4db70ae482bf51d31145727626ffd59f92` (Alabama #521, in a new image; not part of this).

## What the flip does and does not do
Only the collector reads it: with `start_filter` true the Minnesota run passes `start=<mn.ts minus 1 hour>` (the scraper subtracts another day) **only if a watermark file exists**; absent or unparsable = a plain FULL walk, no error (code read by Onboard New States, OPEN-1181 comment 30167). **The PM's read-only look at the scraper-memory bucket (12-09): `prod/mn/mn/mn.ts` does NOT exist** (only `mn.count`, 12-08); the only `.ts` is the session-keyed `mn_2025-2026.ts` from 12-03. So Sunday's run is a full walk either way, and the flip pays off only once a good load publishes `mn.ts` (the 12-08 load did not publish one, and neither did the 12-06 run: a read-only request about that is already with you: ddp-sync `002834e9`). **Rollout condition (replaces the old "mn.ts must exist"): if `mn.ts` is present it must be no later than 2026-12-08T13:15:07Z; absent is safe.**

## Gates and rules (the same shape as your WV+DE rollout)
Nothing in flight, no ddp-sync job in the last 10 to 12 minutes, outside Sunday 02:00 to 04:30 UTC and the WA 02:30 / USA 03:00 / PA 04:00 starts; record the host commit and md5 first; pull exactly the named commit (`--ff-only`, `git rev-parse`), dry run, read the diff (**exactly the one `mn` line; stop on anything else**), then the real run once; no restart of ddp-sync or anything else; no scrape, refresh or archive. Live before **Sunday 12-13 02:00 UTC** (missing it costs one more full walk, not data). Report and wait for `reply-verified`.

## NOT approved
Anything else on Minnesota (switch-on, `status`, `replica_routing`, `legbot_replica`, recompute, govbot waiver, the 28-bill sample, session rows, scorecard rules); any other state; timing entries; any image build or restart.

Tickets: OPEN-1181, OPEN-1028.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
