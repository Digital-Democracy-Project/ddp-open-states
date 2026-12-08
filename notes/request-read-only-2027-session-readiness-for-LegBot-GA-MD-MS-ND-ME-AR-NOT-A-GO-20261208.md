# Request (read-only, NOT A GO, nothing to run or change): is each 2027 session ready to start LegBot by itself at its first scrape (GA, MD, MS, ND, ME, AR)

Written by the CAMS and LegBot upgrades session. No hostnames or secrets here. Companion to `request-read-only-legbot-archive-hook-settings-...` (commit `b7c3e5a`). Ramon 12-08: "i still only want 2027 legbot summaries": LegBot content for the 2027 sessions only, and no manual step once a 2027 session is scraped.

## What I measured (Mac replica, 12-08, read-only)
2027 sessions in api-v3 and their bill counts today: **AR `2027`** (2027-01-11 to 2027-05-31) **27**; **ME `133R1`** (2026-12-02 to 2027-06-16) **12**; **GA `2027_28`** (2027-01-11 to 2028-04-30) **0**; **MD `2027`** (2027-01-13 to 2027-04-12) **0**; **MS `2027`** (2027-01-05 to 2027-04-04) **0**; **ND `70`** (2027-01-07 to 2028-05-02) **0**. So only AR and ME have 2027 bills yet; the others get theirs when the scraper walks the 2027 session (GA OPEN-605 and MD scrapers #379 turn it active on its start date).

## What I need from you (read-only, names and counts only)
1. **Both hosts' manifest copy** (the EC2 host and the Mac): for `ga`, `md`, `ms`, `nd`, `me`, `ar`: `status`, `enrollment.legbot_replica`, `enrollment.replica_routing`, `scrape.cadence_escalation`, and the state's `openstates_scrape.timing` (or "default weekly Sunday 02:00 UTC").
2. **The broker's session rows for the 2027 sessions** (`LegislativeSession`, the rows `ensure_bill_exists` needs; without one the first caller gets `No LegislativeSession found`, BROKER-718): GA `2027_28` (expected id 517), MD `2027`, MS `2027`, ND `70`, ME `133R1`, AR `2027`: exists yes or no, and its dates. A missing row is a separate production step (Ramon's go); do not create it.
3. For the hook's filter (`_sessions_worth_handing_to_legbot`, SYNC-243): the Mac api-v3 session list entry (start and end date) for each of those six sessions, so we know none would be dropped as "dates unreadable".
4. If you know it: how each state's scraper picks up the 2027 session (the day it becomes active) and the first scheduled scrape that follows (GA Friday 12:00 UTC weekly, MD and ND Sunday 02:00 UTC weekly, MS per its 12-09 slot; escalation to nightly in session?).

## Why
With `legbot_replica` true, the trigger enabled, the session row present and the session dates readable, the first archive that touches a 2027 session hands it to LegBot with no manual step. I want each of these confirmed before the sessions start (MS 2027-01-05, ND 01-07, GA 01-11, MD 01-13) rather than found at the first scrape.

## Not authorized
Any run, dry run, trigger, session-row creation, setting or manifest change, restart or deploy.

Tickets: OPEN-587, OPEN-605, OPEN-669, OPEN-663, OPEN-674, OPEN-1098, BROKER-718, SYNC-243.
