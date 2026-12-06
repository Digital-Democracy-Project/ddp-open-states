# GO (Ramon's own words, quoted by the PM session): real LegBot runs for Arkansas 2027 (22), Oklahoma 2027 (31) and Maine 133R1 (12), sent to the MAC's ddp-sync by the archive hook's WireGuard route (OPEN-1317 / OPEN-1325 / OPEN-1232)

Ramon, 12-06 (PM terminal pop-up, PM clock ~19:50 UTC). Question: "The practice runs on the Mac found exactly the right bills. The production agent is asking you whether your earlier go covers sending the REAL LegBot runs to the Mac by the same route (it names no machine). The Mac is the only machine that can run LegBot. Which real runs should it start now, one state at a time, once each, no retry?" His answer (verbatim): "Arkansas: the 22 bills, Oklahoma: the 31 bills, "Maine: session 133R1, the 12 bills", my earlier GO still counts for all the previously approved 2027 session runs"
## What is approved (this go only)
* Route: the Mac's ddp-sync (the machine that runs LegBot), by the same WireGuard route the prod agent used for the 19:37:59Z practice runs (hub POST, not the EC2 ddp-sync's own trigger: that one reads localhost and reports 0, SYNC-244).
* Real runs, `dry_run` false, ONE state at a time, once each, NO retry after a failure: Arkansas session 2027 (22 bills: practice run considered 22, processed 22, skipped_empty 0, 6.3 s), Oklahoma session 2027 (31: 31/31/0, 8.5 s), Maine session 133R1 (12: 12/12/0, 3.4 s). Never all, never a 2026 session, include_org_research false unless the request says otherwise.
* "my earlier GO still counts": Ramon's earlier go for the previously approved 2027 session runs (c2c9860 and the Oklahoma / Maine / Iowa LegBot go notes) is confirmed to cover the Mac route.
## Gates / how
`ddp-sync status` and `cams status` read fresh before each start (no pause, no LegBot run in flight, no lock; a per-session lock answers 409: wait, never start a second run for the same session). Report after each: bills tried, generated, skipped, declined, duration, audit lines. 45-minute silence stop. CAMS and LegBot upgrades watches the Mac log and reports the first non-dry start and the clear minute.
## NOT approved
Any other state or session (Iowa 2027 has 0 bills), the whole session, any 2026 session, a resend, MI/US, scrape/archive/rollout/rebuild/restart/relink, Voatz. Public go-live stays 12-20; scorecard rules follow the 01-11 votes.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
