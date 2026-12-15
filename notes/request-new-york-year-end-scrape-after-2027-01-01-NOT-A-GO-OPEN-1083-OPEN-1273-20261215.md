# REQUEST (NOT A GO): New York, ONE year-end scrape of session 2025-2026, started after 00:00 UTC on Friday 2027-01-01, LegBot paused, nothing else (OPEN-1083, OPEN-1273). Written 2026-12-15 by the State Specific Handling session. Nothing here is a go. Part 0 is read-only and can be answered any time; the run holds until a go note that quotes Ramon's own words naming New York, the session and the day.

Marks: [read] seen in a public note, ticket or PR; [derived] my reading of code or arithmetic; [unknown] not verified. Counts only.

## What I need from you (numbered)
1. **Part 0, read-only, any time before 2027-01-01:** (a) the New York baselines below, read on production; (b) New York's manifest `legbot_replica`, `status`, `archive.enabled` as the host reads them now, and the host LegBot trigger setting; (c) `ddp-sync status`: is the LegBot pause still ON, and is any LegBot run waiting (for any state, and New York in particular); (d) the New York session list as the data service serves it (codes, start and end dates: the hand-off filter reads exactly this); (e) the live scrapers image line a task would print and the live revisions; (f) whether the Senate District 12 member-elect's person row (membership start 2027-01-01) is in production (see People precondition).
2. **Part 1, the one trigger, HOLDS** until a `go-` note quotes Ramon's own words: ONE `POST /ddp-sync/v1/trigger/openstates-scrape/ny?sessions=2025-2026`, no `full`, no `skip_people_check`, no retry, no other argument, launched when your host clock reads **2027-01-01 00:00 UTC or later**.
3. **Part 2:** one report with the exact lines (image line, run time, the baselines after, the LegBot hand-off log line, errors), then stop until I post `reply-verified-new-york-year-end-20270101` (NOT A GO).

## What this is and why (plain words)
New York's 2025-2026 session ends 2026-12-31 and the Governor keeps signing and vetoing bills through December. One last read stores those actions. Ramon's own words, recorded in the 12-14 relay: no New York timing entry before 2027-01-06, and "we can run one manual scrape of New York at the end of the year". New York is `scraping`, not live: the site, scorecards, alerts and maps show nothing new from this run; Voatz stays off. **What Ramon wants the run to capture beyond "the Governor's December signings and vetoes" is [unknown]**: see Question for Ramon.

## Facts the timing rests on
* **New York has no scheduled run** [read]: `scraping`, no `openstates_scrape.timing` entry, so ddp-sync does not start it (SYNC-223). The held timing entry (ddp-sync #398, replaces closed #372) stays held until at least 2027-01-06 and Ramon's go naming New York and the day [read, PR body].
* **A manual run is the same pipeline as a scheduled one**: scrape, load, archive, then the LegBot hand-off [derived from ddp-sync code]. What stops a 2026 LegBot walk is not "manual" but the gates below.
* **The 2027 flag flips by itself on 2027-01-06**: the scraper reads the date once when a task starts; before that only 2025-2026 is active, so `sessions=2025-2026` is the explicit and the default session on 01-01 alike [derived, scrapers `ny/__init__.py`]. That an explicit `sessions=2025-2026` is accepted is read from code, **never run** [derived].
* **New York's LegBot flag is ON and the pause is ON** [read]: `legbot_replica` true on the host since 2026-12-14 (manifest `327db063`), host trigger setting true (your note of 12-14), and your 12-14 Texas note says "the LegBot pause is ON"; the 12-15 Texas go relay lists "any change to the LegBot pause" as not approved. No New York archive has changed a document since the flag turned on, so no New York LegBot run is waiting [read, your 12-14 note: "no archive has changed a New York document yet"].
* **The finished-session filter (SYNC-243)** [derived, ddp-sync `openstates_archive.py`]: after the archive, the hook keeps a touched session only if it starts in 2027 or later, or has a blank end date, or its end date is today or later, with "today" the UTC date when the hook runs and the dates read from the data service. New York 2025-2026 ends 2026-12-31 [read, my replica copy], so from 2027-01-01 00:00 UTC it is dropped with the log line `archiver_triggered_legbot_session_dropped_finished`; before that it would be kept, and a changed 2026 document would hand LegBot all 25,557 bills (about 158 to 217 hours of local model time; the cost figure is from earlier notes and not re-measured). 2027-2028 (start 2027-01-06, 0 bills) always counts as open, but this run touches no 2027-2028 document.
* **The protection is two things, not one:** the pause (nothing starts) and the date (nothing is eligible). The run is launched only after 00:00 UTC on 01-01, and the archive ends about 14 hours later, so the date test sees 2027 [derived: the 12-12 run took 13 h 22 min plus load and archive].
* **Site constraints** [read]: NY reads the Senate open-legislation API with a key (one request per bill, about 10 a second) and the Assembly site per bill; no WAF profile; the 12-12 full run (13 h 22 min) logged no refusal. **The 12-12 probe made several thousand requests before it was stopped (OPEN-1652): that is why no probe-style run and no second parallel New York task is part of this request.**

## Part 0 baselines (read-only SQL, production; session `2025-2026`; I read these on my copy on 2026-12-15, so equality is the test)
| item | my copy (2026-12-15) | source |
|---|---|---|
| bills | 25,557 | [read] |
| vote events | 10,553 (last floor vote dated 2026-06-05) | [read] |
| person votes / unresolved voters | 590,293 / 0 | [read, 12-12 report and my read-back] |
| bill versions (documents) | 30,338 | [read] |
| person sponsorships | 110,825 (110,143 resolved people + committee sponsors) | [read] |
| labels passage / committee-passage / none | 5,451 / 5,012 / 90 | [read] |
| bills with latest action in December 2026 | 334; newest stored action date 2026-12-11 | [read] |
| bills delivered to the Governor in December | 320 | [read] |
| signature actions / veto actions (whole session) | 1,130 / 161; newest signature 2026-11-24 | [read] |
| bills in 2027-2028 | 0 | [read] |
| duplicate vote dedupe keys | 1 (already there on 12-12) | [read, 12-12 report] |
Ask for the same lines on production: `select count(*)` of bills, vote events, person votes, versions, person votes with a null voter, bills with `latest_action_date >= '2026-12-01'`, for the session. **LegBot state: coverage was "0 of 25,557 bills" at your 12-14 check** [read, broker readiness]; the Mac copy holds no LegBot output [unknown beyond that]: please read how many New York 2025-2026 bills have LegBot output today (expected 0).

## Part 1: gates before the trigger (stop and report on any difference; no automatic rollback)
1. Host clock is **2027-01-01 00:00 UTC or later**; this is not a Friday-night start: **never launch before it**.
2. The first scrapers image line a task prints names scrapers `db526793` and core `7cb0a21e` (v204), or newer with the newer commits named in your note first (if newer: STOP and tell me, I re-read what changed).
3. Nothing in flight for New York; no ddp-sync job started in the last 10 to 12 minutes; not at a nightly state's 12:00 UTC start (South Carolina and Tennessee run then); no ddp-sync restart planned during the run.
4. **LegBot pause read first: ON**, and `ddp-sync status` shows no waiting New York LegBot run. If the pause is OFF, or a New York run waits: STOP and tell me (a resume releases every waiting LegBot run).
5. The data service lists New York 2025-2026 with end date 2026-12-31 and 2027-2028 with start 2027-01-06 (Part 0 d). If either differs, or the end date is blank: STOP (a blank end date would keep the session open for LegBot).
6. Restore point: record "now" and take the same vote-row backup as on 12-12 (New York 2025-2026 vote rows, 10,553 expected). People: Part 0 baselines equal mine.

## Stop rules (during and after)
* A refusal, 403, 429 or challenge line from either site: stop, report the count, no retry. A task over 18 hours: report, no retry.
* Any count below its baseline (bills, vote events, person votes, versions), any new duplicate vote key, any unresolved voter or sponsor above 0: stop and report before anything else.
* **Any New York LegBot run starting**: tell me and Ramon at once. Do not kill a worker (the model pool is shared). Ramon runs the pause himself; resume only on his words.
* Do not start a second New York task; no retry of a failed run.

## What I check on my copy afterwards (read-only, my copy lags up to ~30 minutes)
1. Bills, vote events, person votes, versions equal Part 0 or higher; vote events and person votes equal exactly (no floor vote after 06-05 is expected).
2. Unresolved voters and unresolved person sponsorships: 0 and 0; Stage 3 `quality_check.py --structural ny`: 5 of 5.
3. Labels: passage 5,451, committee-passage 5,012, none 90 (a change here is a label bug, not a Governor action).
4. New signature and veto actions after 2026-11-24 (count, newest date); bills delivered to the Governor with no action yet (see Question).
5. Other states unchanged; whole-table totals changed only by New York rows.
6. LegBot: your log line is `archiver_triggered_legbot_session_dropped_finished` (end date 2026-12-31) or `archiver_triggered_legbot_no_sessions_touched`; no New York LegBot run in `ddp-sync status`.
7. `validate_bill_stages --jurisdictions ny` unchanged in shape (passed-one-chamber 6,833 on 12-12).

## Expected [derived, not measured]
Bills 25,557 (+0 to a few), vote events 10,553, person votes 590,293, versions about 30,338 (a signing usually changes actions, not a text version; a chapter-law version would add some). A run that changes no document ends in "no sessions touched".

## The exact words Ramon must say at prod (suggested, not his)
"Yes, one New York scrape of the 2025-2026 session, started after midnight UTC on January 1, with a saved copy first; LegBot stays paused; nothing else (Recommended)". A go that does not name New York, the session and the day does not cover this.

## Not authorized by this note
Any other state, `all`, `full=true`, a retry, a second run, any run before 2027-01-01 00:00 UTC, the 2027-2028 session, a timing entry (#398), a LegBot resume or pause change, a manifest change or rollout, a restart, a manual LegBot trigger, a recompute, Voatz. Also not covered: Governor actions taken after the run (see below).

## Question for Ramon (plain words)
"The New York year-end scrape captures what the Governor did up to the moment it runs. Do you want it on January 1 only, or a second look later in January if bills delivered in December still have no signature or veto?" **[unknown]**: New York's official sine die, and whether the Governor can still act on December-delivered bills after 12-31, are not verified (Research Questions has not found them); the Part 0 and read-back counts of delivered-but-unacted bills will show the size.

## People precondition (OPEN-1273): what must be true before 2027-01-01
* **Finding [read]:** the district 12 line in the people fork was a **vacancy line** in `settings.yml` (upper district 12, vacant until 2027-01-01), not a role. The previous holder's role ended 2026-08-07 (retired file); the member-elect (won the 2026-11-03 general election, NYC Board of Elections recap read by Review Tickets; state canvass not verified, state board site returned 403) has a role starting 2027-01-01.
* **Already done:** people fork PR #84 merged 2026-12-10 (merge `72e7b7c6`), which adds the new member file and removes the vacancy line in the same PR; **no open people PR mentions OPEN-1273 or New York** [read, search]. The relaxed lint (`--ignore-role-warnings ny`) exited 0 on 2026-12-31, 2027-01-01 and 2027-01-02 with #84; main alone fails on 2027-01-01 without it [read, OPEN-1273 comment 29286]. Nothing for me to build.
* **Does the year-end scrape need it? No** [derived]: the stored 2025-2026 votes end 2026-06-05 and the seat's previous holder served until 2026-08-07, so no vote or sponsor in this run resolves to the new member; the member's role starting 01-01 only matters from 2027-01-06 (2027-2028 sponsors) and for lint/CI from 01-01.
* **Ask, read-only (Part 0 f):** is the member-elect's person row with a 2027-01-01 membership already in production? My copy has it (1 person; membership start 2027-01-01) [read], so a people load after 12-10 reached it [derived].
* **What only the people fork needs (no PR now):** (1) confirm the members elected on 2026-11-03 who start 2027-01-01 are in the fork; today only the district 12 file carries a 2027 start (213 legislature files, one per seat) [read, fork main]: whether other seats change hands is [unknown] until the Senate and Assembly publish; (2) each such file needs official sources and no invented offices, photo or birth date (as #84 did); (3) any change lands before 2027-01-06 so the first 2027-2028 sponsor resolves; (4) executive-office roles that end 2027-01-01 (three files) are not legislators and are not used for sponsor or voter resolution [read].

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
