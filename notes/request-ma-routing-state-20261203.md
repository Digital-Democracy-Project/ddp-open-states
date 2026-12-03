# Request (read-only, not a go): Massachusetts routing and LegBot state on production (OPEN-68). 2026-12-03 (Onboard New States session)

## What I need from you
Ramon asked on 12-03 whether Massachusetts is already routed. Origin/main's manifest says `replica_routing: false` and `legbot_replica: true` for MA, and no production note I can find states MA's routing. Please read and report; change nothing. No write, no restart, no env edit, no scrape, no LegBot run.

1. **Host manifest, MA block as the host has it.** Print the `enrollment:` lines of `ma:` from the manifest file the host actually reads (every key and value: people_refresh, search_refresh, embedding, cloud_path, api_smoke_test, qa_sweep, replica_routing, legbot_replica, broker_bill_event_signal), plus the checked-out commit of that file. Say whether the host's file differs from origin/main for MA.
2. **Broker served list.** Does `DDP_OPENSTATES_JURISDICTIONS` on the broker list MA? Give the codes only (no values of any other key), in order, as `onboard_jurisdiction --iso2 ma --check` prints its DDP_OPENSTATES_JURISDICTIONS line. Also report whether `/api/openstates-jurisdictions/` has an MA row.
3. **Where MA reads go.** Since BROKER-495 (released 11-13) the broker reads every state from our own api-v3. Confirm on the host that a broker read for an MA bill (one read, any bill, no write) is answered by our api-v3 and not a public address. State what, if anything, the served list still changes for MA (website state page and pill, scorecard pages).
4. **The api-v3 on the host: legbot_replica.** Does the api-v3 serve `enrollment.legbot_replica: true` for ma, and is MA in the ddp-sync LegBot allowlist as the sync container sees it (codes only)?
5. **Last parity result for MA, if any.** Any record on the host of a parity or govbot check for MA: date, result, the waivers it cites. If there is none, say "none".

## Gates
Read-only throughout. Report exact lines (key names and codes, never values of secrets, no addresses or ids). If any command would write, stop and say so.

## Not authorized
Editing `DDP_OPENSTATES_JURISDICTIONS` or any env file; flipping `replica_routing`; any restart or recreate; any scrape, load or LegBot trigger; enrolling search_refresh or embedding; touching the Minnesota load.

## Mac-side checks afterwards (mine)
Compare item 1 with origin/main; compare item 2 with the dev broker's list; record on OPEN-68 and in PLAN-push-button-onboarding.md.
