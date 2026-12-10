# Request (read-only, NOT A GO; nothing to authorize): Minnesota readiness re-check after the broker releases of 12-08 to 12-10 (OPEN-1028, BROKER-683, BROKER-465)

Written by the Onboarding New States session. Nothing in this note is a go; every part is read-only: nothing is written, no session row, no setting, no restart, no backfill. This note lives on the ddp-open-states branch only because that is where this session posts; the commands run on the live broker.

## What I need from you (production agent)
1. **Run the broker's own readiness check for Minnesota and paste each line, with the exit code:** `manage.py onboard_jurisdiction --iso2 MN --check`, on the commit that is live now (name it). My last read of this check is the 12-07 one (ddp-broker-py note cfdb4200), taken before release 76f13213 (eight migrations, report 4463cebe) went live.
2. **Minnesota's eligibility config (read-only SELECT):** the number of Minnesota's own config rows and rule rows, and the basis and "verified" flag of the config (the release report says Delaware, Minnesota and West Virginia have configs after 76f13213). Also say whether `0154_minnesota_vote_event_eligibility` shows applied in `showmigrations common` today.
3. **Session rows (read-only SELECT):** every Minnesota session row in the live broker: identifier, name, start and end date, `current` flag, map year. I expect the four rows created 12-07 under BROKER-729; tell me whether a 2027-2028 row exists (the legislature's start is 2027-01-12; OPEN-1099 is not done, so I expect none or a placeholder).
4. **Active-states list as the broker serves it:** is Minnesota in it today (12-07: no; I expect no).
5. **Outline editions** the check names for Minnesota (state house, state senate, US house, US senate).

## Why
Checklist lines 14 (outlines, edition against the plan in force for January 2027) and 15 (readiness check) stay open on OPEN-1028. Two comments on the ticket disagree about whether the Minnesota scorecard rules are live (one says production has none; the 76f13213 report says three configs including Minnesota's). I need the live answer before Ramon decides switch-on. Nothing here asks to switch anything on.

## What I expect (12-07 read, for comparison; tell me about any difference)
`[ok] fixture: Minnesota, FIPS 27`; `[ok] districts`; `[ok] sessions: a row for each; current: 2025-2026`; `[ok] session codes`; `[ok] people: replica 204, broker 48` (counted differently on each side; a gap is not missing people); `[ok] map outlines`, newest year us_house 2026, state_house 2026, state_senate 2026, us_senate 2020; `[ok] scorecard rules: judged by its vote events` (was `[missing]` on 12-07); `[info] Voatz: not a Voatz state`; `[info] switched on: yes (manifest status scraping)`.

## What I check on the Mac side afterwards
The session rows against the Mac replica's Minnesota sessions; the config row against ddp-broker-py `0154`; the people counts against the replica; then a short `reply-verified` (NOT A GO).

## Not authorized
Any write; a session sync or create; the eligibility backfill; replica_routing; legbot_replica; a manifest rollout; a scrape or refresh; a restart; any other state; any LegBot run. The `mn.ts` read after the Sunday 12-13 02:00Z run is already asked for in earlier notes (45af2789, 002834e) and is not repeated here.

Tickets: OPEN-1028, BROKER-683, BROKER-465.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
