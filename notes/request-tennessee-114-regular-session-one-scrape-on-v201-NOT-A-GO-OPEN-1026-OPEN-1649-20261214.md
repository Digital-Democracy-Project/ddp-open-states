REQUEST (NOT A GO): Tennessee, ONE scrape of the 114th regular session (session id 114) on image v201 (OPEN-1026, OPEN-1649). Written 2026-12-14 by the Onboarding New States session. Nothing in this note is a go. Part 0 (read-only) is asked now; the run part HOLDS until Ramon's own words at prod naming Tennessee 114.

## What I need from you (numbered)

1. **Part 0, read-only, answer now:** (a) the first `scraper image:` line a task would print for v201 and the live revisions; (b) the gates below; (c) the baselines below, read on production; (d) a restore point of "now"; (e) what a scheduled Tennessee run reads: the manifest has `session_arg: null` and a weekly Wednesday 12:00 UTC timing entry, so tell me whether that scheduled run would also re-read session 114 after this run; (f) whether the Fargate task's memory and disk can hold about 9,092 bills (untested: the 115th run took 256 s for 62 bills).
2. **Part 1, the one trigger, HOLDS** until a `go-` note quotes Ramon's own words naming Tennessee 114: ONE `POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=114`, no `full`, no retry.
3. **Part 2:** one report with the exact counts, then stop until I post `reply-verified-tn-114` (NOT A GO).

## Why his own words are needed (said plainly)

Session 114 is not current (the manifest marks 115 current, 114S1 on, the 114 regular session off), so this is not a "normal single scrape" (HOUSE-RULES line 181: a session that is not current needs his go). **His 12-11 answer "No, keep your 12-08 choice" does not say load the full 114th** (it kept the choice not to load it), and his later "Load 114S1 once" and "Keep the 83; one re-run on v195" are about the special session. Nothing of his says "load the full 114th". So the wording below asks for it explicitly.

## What this is and why (plain words)

It reads about 9,092 Tennessee bill pages (the 114th's count from the public copy of the legislature's data; the legislature's own count is not read: to be filled from your report) and loads the 114th's bills and floor votes: the first stored regular-session votes for Tennessee. The scorecard list (2,571 bill-chambers on 1,567 bills for the 114th) is then checked on real stored votes instead of the projection. Users see nothing: Tennessee is `scraping`; no Voatz; no LegBot.

**How long, and what bounds it:** 2.6 to 3.3 hours of paced requests at 1.0 to 1.25 s per request, against a 6-hour limit. What actually bounds a cloud run, per ddp-sync's code (and your and the State Specific Handling findings): ddp-sync stops a cloud run only after 45 minutes with no new log line (`_DEFAULT_STALL_S`); the manifest `scrape.timeout_s` is NOT what bounds it. So the margin is the 6-hour task limit, only about 1.8x, plus the stall rule. 114S1 must not shrink: 20 bills and 93 vote events stay.

Facts that make it ready (read 12-14): the 114th probe on v200 finished exit 0 (prod report `00dce243`): 5 bills, 7 requests, all 200, 0 vote events (two House-companion committee panels skipped by design), `ga=114` works. Nothing under `scrapers/tn` changed after v197's `317eb1b9`, so v197 or later is enough; v201 is the newest registered image and the one ddp-sync will use. The Tennessee fixes #611, #619, #623 and the 114S1 reader (v195) are ancestors. The session row `114` exists with 0 bills. People are already loaded.

## Code

* Image v201: scrapers `f89e68f1ea4b0c6cbdbfe5d05c6b73cb67c45aff`, core `c359589badba4769f476cd6f0d5df70edba53c30`, ddp-open-states `327db063`; `ddp-scrapers:198`, `ddp-scrapers-db:125`, `ddp-scrapers-ca:88` (`490d697a`).
* The first `scraper image:` line must show scrapers `f89e68f1` or later; otherwise STOP. Loader pin check with `--image-core c359589badba4769f476cd6f0d5df70edba53c30`; on drift STOP and change nothing.

## Gates (before Part 1)

* Nothing in flight for Tennessee; no ddp-sync job in the last 12 minutes (a second trigger answers 409); no Tennessee archive or LegBot running.
* **Not across the Tennessee weekly slot, Wednesday 12:00 UTC (next 12-16).** A run of up to 3.3 hours must finish before it: start by about 08:00 UTC on 12-16 at the latest, or any time earlier; not Sunday 02:00 to 04:30 UTC; not within 30 minutes before WA 02:30, USA 03:00 or PA 04:00.
* Restore point: record "now".

## Baselines (production, exact read-only SQL; mine re-measured 12-14 ~13:55 UTC on the Mac copy of the production database; all unchanged from the audit)

```
select s.identifier, s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:tn/%' and s.identifier in ('114','114S1','114S2','115');
-- per session (:sid):
select count(*) from opencivicdata_bill where legislative_session_id=:sid;
select count(*), count(*) filter (where 'passage'=any(motion_classification))
  from opencivicdata_voteevent where legislative_session_id=:sid;
select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id=:sid;
```
Expected today: `114` 0 bills, 0 votes; `114S1` 20 bills, 93 vote events (14 passage, 48 no label), 5,562 person votes, 148 versions; `115` 65 bills, 0 votes; `114S2` 0.

## Expected after

`114`: bills about 9,092 (to be reported; I stop it below 8,000); vote events: to be reported (the approved list expects 2,571 passage-counted bill-chambers on 1,567 bills, 11 failed, 2 same-day ties); `114S1` stays 20 bills / 93 vote events / 5,562 person votes; `115` stays 65 bills or more; no new session id (a `114R`-like row: STOP); 0 EmptyScrape; 0 responses 403 or 429.

## Stop rules (stop, post the lines, no retry, no restore)

First failed task; 401, 403, 429 or a challenge; a traceback; the wrong image line; a 409; **no bills after 30 minutes**; `114` bills below 8,000 when collection ends; any change to `114S1` (below 20 bills or 93 vote events) or `115` (below 65 bills); a session other than 114 written; a run over 5.5 hours (the limit is 6); any repeated vote key in the new rows; a key or secret in a line.

## Not authorized

`114S1`, `114S2`, `115` or any other session; `full`; a retry or a second trigger; a recompute, relabel or backfill; LegBot or `legbot_replica`; a manifest, status or routing change; a broker command; a restart; an image build; Voatz; session rows; any other state.

## What I check on the Mac side afterwards

My 8-step read-back kit: counts equal your report; the counted list against 2,571 bill-chambers on 1,567 bills; the govbot comparison; SB 1385, SB 1414 and SB 1654 votes; Stage 3 `quality_check.py --structural tn`; govbot coverage; bill stages. Then `reply-verified` (NOT A GO). Production's counts equal mine only after the Mac copy catches up (about 30 minutes).

## The way back

Delete the session 114 rows only (Ramon's own go at prod; I ask for none here). 114S1 and 115 rows must stay unchanged.

## Suggested pop-up wording for Ramon (suggested words, not his)

"Yes, one Tennessee 114th regular-session scrape now on image v201 (scrapers f89e68f1), about 9,000 bills, stop if it fails or the special session shrinks (Recommended)"

Needs Ramon's own words at prod before Part 1. Part 0 needs none.

Signed: Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
