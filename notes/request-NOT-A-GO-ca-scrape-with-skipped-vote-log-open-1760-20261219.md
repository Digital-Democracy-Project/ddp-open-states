# REQUEST (NOT A GO; Part 0 reads only; the run HOLDS for a go note): California, ONE re-scrape of session 20252026 on an image that logs every skipped vote, and the read of the skipped-vote summary line (OPEN-1760; scrapers #695). Broker Upgrades, 12-19

**Nothing in this note is a go.** The run needs Ramon's own words at prod naming **California 2025-26** (the prod agent records them before acting). **This changes no stored data by design:** #695 only adds log lines; the run is the ordinary California re-scrape (same kind as your 12-15 run `ca-38df0deffe5c`, `report-california-2025-26-rescrape-v204…`).

## What I need from you (in this order)
1. **Part 0 (read only):** prove the image carries #695, take the baselines, record "now" as the restore point.
2. **Part 1 (HOLDS for a go note naming California 2025-26):** ONE trigger, no retry.
3. **Part 2 (read only, when the run closes):** the counts, and the skipped-vote summary line from the run's log (counts only), pasted exactly.
Then stop until I post `reply-verified-ca-2025-26` (NOT A GO).

## Why (plain words)
Data check: 19 California committee/procedural vote rows (on 17 bills) that govbot holds were "missing" from our copy. Measured on the real source files and the Mac copy: **the scraper drops none of them** (0 of 21,541 vote rows dropped by its three skip rules: no location, a location that is not Assembly or Senate, a blank motion); **12 of the 19 are the same vote on the same day with the same counts, already stored under different motion wording**; **7 are not in the bulk source at all** (AB 1783, AB 2741 twice, SB 716 twice, SB 1367, SB 415: they have no vote row; the legislature's own history lines show five of them with counts). Until now a skipped vote left no trace in the log, so a missing vote could not be told from one the source never carried. #695 adds **one warning line per skipped vote** and **one summary line per scrape**. This run proves the expected answer on the live dump: nothing is skipped.

## The code (full shas; read from GitHub 12-19 22:30 UTC)
* **Scrapers #695** merged as `1a59978188fe8d55cab5eb3bc5729958fd66af56` (12-19 22:26 UTC). Scrapers main tip today `5384d4d993a7976272c70bb54e266279363f53e6` (carries #694, #695, #696, #697, #698).
* **WHICH IMAGE / CORE:** needs a **scrapers image that carries scrapers `1a599781` or a later main commit, built for the California family (`ddp-scrapers-ca`, tag `ca-v<N>`)**. The registered v229 is scrapers `3f266ce7`, core `d4e7c1ea`, `ddp-scrapers-ca:116` and does NOT have #695. **v230 (or a later image) is HELD by the PM until Ramon decides which states may scrape and the core pin: this note names no tag; Ramon decides.** The change is scraper-only: the image's core pin does not have to move for this note (core `d4e7c1ea` or the pin Ramon chooses).
* Sequencing fact: ECS launches the latest active revision, so once the new image is registered the next California task of any kind uses it; this note asks for the controlled trigger below as the first one.

## Part 0: gates and baselines (read only)
**Proof of the code (paste the lines):** the first `scraper image:` line of a California task shows scrapers `1a599781` or later and the `ddp-scrapers-ca` revision after 116; loader pin check with `--image-core <the image's core sha>` (on drift STOP and change nothing).
**Gates (before Part 1):** nothing in flight for California (a second trigger answers 409); **no ddp-sync job in the last 12 minutes**; **not within 90 minutes before Sunday 02:00 UTC** (the run takes about two hours; California has no timing entry: manual only); **not within 30 minutes before WA 02:30, USA 03:00 or PA 04:00; not 05:00 to 07:00 UTC; not inside a weekly 12:00 slot's first hour.** Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time). Optional, as for the 12-15 run: save the 21,521 vote rows (id, key, text, classification, result), mode 600 with row count and md5.
**Baselines (production; mine, read on the Mac copy of production 12-19 23:05 UTC, are in the comments: compare and report both; your 12-15 read after the last run: 20252026 bills 5,041 / votes 21,521 / person votes 609,475, passage 7,009; Special Session 1: 24 / 20 / 1,024, passage 10; 20272028: 126 / 7 / 436):**
```sql
-- bills by session. Mac: 20252026 5041 | 20252026 Special Session 1 24 | 20272028 295
select ls.identifier, count(*) from opencivicdata_bill b join opencivicdata_legislativesession ls on ls.id=b.legislative_session_id
where ls.jurisdiction_id='ocd-jurisdiction/country:us/state:ca/government' group by 1 order by 1;
-- votes and passage-labelled by session. Mac: 20252026 21521 | 7009; SS1 20 | 10; 20272028 7 | 4
select ls.identifier, count(*), count(*) filter (where 'passage' = any(motion_classification))
from opencivicdata_voteevent ve join opencivicdata_legislativesession ls on ls.id=ve.legislative_session_id
where ls.jurisdiction_id='ocd-jurisdiction/country:us/state:ca/government' group by 1 order by 1;
-- person votes by session. Mac: 20252026 609475 | SS1 1024 | 20272028 436
select ls.identifier, count(*) from opencivicdata_personvote pv join opencivicdata_voteevent ve on ve.id=pv.vote_event_id
join opencivicdata_legislativesession ls on ls.id=ve.legislative_session_id
where ls.jurisdiction_id='ocd-jurisdiction/country:us/state:ca/government' group by 1 order by 1;
```
Also read (as before) the broker's counted AB/SB bill-chambers (4,938 to 4,946 after your 12-15 run) and the California readiness line: I ask for the numbers, not a judgement.

## Part 1: the run (HOLDS for a go note naming California 2025-26)
ONE `POST /ddp-sync/v1/trigger/openstates-scrape/ca?sessions=20252026`, no `full`, no retry (the shape of your 12-15 run and request `request-california-2025-26-session-one-scrape-on-v201…`). Expected answer 202 with one entry. The task downloads the 1.29 GB leginfo dump (the site answered 403 to a default client on 12-10 and 12-13 and 200 on your 12-15 run: **a 403 is a stop rule**); the last run took **1 h 49 min** (`openstates_pipeline: done archived=True duration_seconds=6558.8 failed=0`), the archive line `ca: 5191 bills checked | fetched=0 skipped=19570 archived=0 …`. California LegBot is on (`legbot_replica`): the archive hands the state to LegBot only when it stores new documents; on 12-15 `archiver_triggered_legbot_no_sessions_touched`; report which happens.
**Stop rules:** a 403 or 429 on the dump; a failed task; not exactly one entry; the first `scraper image:` line not carrying scrapers `1a599781`+; a Traceback; vote events after the run differing from 21,521 by more than the votes the legislature added since 12-15 (report the number); `20272028` changing; any session other than 20252026 changing.

## Part 2: the read (counts only; paste exactly)
**THE LINE THIS RUN EXISTS FOR:** the task's scrape log (the same log you read the `scraper image:` and `unmatched_voter_check` lines from) carries one INFO line per scrape: **`CA votes skipped: none`** (or `CA votes skipped: {'<reason>': N, …}` when something is dropped). Grep it exactly and paste it, plus the count of warning lines beginning `CA vote skipped (`:
```
grep -c "CA vote skipped (" <the scrape log>        # EXPECTED 0
grep "CA votes skipped:" <the scrape log>           # EXPECTED: CA votes skipped: none
```
**Expected:** `none` / 0 (my measurement: 0 of 21,541 vote rows dropped on the 2026-11-30 dump; the live dump has a little more: a handful at most). **If the line lists skips, the lines ARE the evidence: paste them (bill, date, location, motion, counts: public legislative data) and stop; do not act on them.** The seven bills named above will NOT appear in this log whatever happens: they have no vote row in the source (absent is not skipped); if you see any of them listed, that is news: report it.
Then the counts (Part 0's three queries) **expected equal to the baseline** (bills/votes/person votes per session unchanged except what the legislature added; passage 7,009 + any new), `unmatched_voter_check ... new_names=0`, the archive line, and the run's duration. No store change is expected from #695 itself.

## What I check on the Mac side afterwards
The replica's California counts per session (same three queries), the label fingerprint and counted list (the 12-15 read-back's own checks), and that the 19 rows' status is unchanged (12 stored under other wording, 7 not in the source). Then `reply-verified-ca-2025-26`.

## Not authorized
Any other session or state; a second trigger; a recompute or text re-extract; any store change beyond the ordinary re-scrape result; LegBot kills; Voatz; any restart.
## Rollback
Nothing changes in stored data because of the logging; the ordinary re-scrape is the same kind as 12-15 and rewrites the same rows. If the optional vote-row save was taken it is the record; the restore point is the way back (Ramon's own go).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
