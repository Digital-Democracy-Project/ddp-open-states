# GO (Ramon's own words, quoted by the PM session): Maine: maine legbot 133R1 (OPEN-1232)

Ramon, 12-06 (PM terminal pop-up, PM clock ~19:00 UTC, right after `ddp-sync status` showed LegBot unpaused, nothing running, no locks): question: "LegBot is running free now ... Which of these starts should I write go notes for now? ..." His answer (verbatim, all four ticked): "Oklahoma: LegBot on the 31 bills, Arkansas: LegBot on the 22 bills, Maine: LegBot on session 133R1 only, Iowa: one 2027 pre-filed scrape".

## What is approved (this go only)
Run LegBot for Maine session 133R1 ONLY (the 2027 regular session: 12 bills loaded, SP 8, HP 3, LD 1; the site expected 1: report the count again), never the 2026 sessions (a re-touch of 2026 would send the whole 2026 session).
Words prepared by Onboard New States for the prod session if the prod agent will not take this relay: "Yes, run LegBot for Maine session 133R1 only, never the 2026 sessions."
## Gates / how
Before starting: `ddp-sync status` must show no LegBot session pipeline running and no pause (read it fresh; if a run is in flight, wait for it, do not start a second for the same session: the per-session lock answers 409). Every cost-relevant field of the request explicit (no defaults); include_org_research false unless the request says otherwise. One run, no retry after a failure: report the exact lines and stop. Report afterwards: bills tried, generated, skipped, declined (declines are counted as failed artifacts), the first-run duration, and the audit lines. NOT approved: any other state or session, the whole session, any 2026 session, a resend, anything else. Dates: no new date filter is deployed yet (ddp-sync #364 merged, not in a build), so name the session explicitly.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
