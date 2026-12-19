# REQUEST (NOT A GO; nothing here has been run or approved): Maryland, one full re-read of the 2026 and 2026s1 roll calls with scrapers #697 (votes dated by Calendar Date, OPEN-1764), with the vote-key check done first. Broker Upgrades, 12-19

**What I need from you (prod agent).** Nothing yet except the read-only Part 0 prints, which you may run any time. **Parts 1 to 3 wait for Ramon's own words in your session, and for the scrapers image v230 (HELD by the PM until Ramon decides which states may scrape and the core pin); I never state a go he did not give.** When he has spoken, do only the parts he names, in order.

1. **Part 0 (yours, read-only, now):** code check, restore point, baselines, the way-back list, the broker's counted list.
2. **Part 1 (held): one hand-started full run** `POST /trigger/openstates-scrape/md?full=true&sessions=2026,2026s1` (the same call as the 11-24 full run).
3. **Part 2 (yours, read-only, after the run):** the numbers below.
4. **Part 3 (yours, read-only, after the load):** the broker's counted list again.

## What it does and why (plain words)
Maryland's roll-call PDFs print two dates: the **Calendar Date** (the day the vote was taken, the day the bill page's action line shows) and the **Legislative Date** (the legislative day, days or weeks earlier). Our scraper stored the Legislative Date. Measured on the Mac copy 12-19: **only 21 of 2,448 stored 2026 passage votes fall on govbot's action day for the same bill and chamber** (59 are 1 to 3 days early, 1,048 are 4 to 14 days early, 1,140 are over 14 days early, 180 later; 1,302 are dated before the bill's own Second Reading Passed). Tallies and results are right; only the dates are wrong. **#697 (merged 12-19 22:30Z, merge `2640fc8bea49b2e4da21990b801b7c5df820235a`) dates each vote by its Calendar Date** (the Legislative Date only when a PDF prints no Calendar Date, with a warning). Nothing in Maryland changes until a run loads the votes again.

## WHICH IMAGE / CORE
* **A scrapers image that carries merged scrapers `2640fc8bea49b2e4da21990b801b7c5df820235a` (#697).** Scrapers main today is `5384d4d993a7976272c70bb54e266279363f53e6` (#698); v230 will be built from it. The live v229 (`ddp-scrapers:226`, `-db:153`, `-ca:116`, scrapers `3f266ce7`) does NOT carry #697. Print the revision and its scrapers commit; it must contain `2640fc8b` (`git merge-base --is-ancestor 2640fc8b <image commit>` on the scrapers fork, or the PM's facts note).
* **Core: `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` is enough** (no core change is part of #697); stop only if the image pins an older core.
* **A caution that is not Maryland's:** v230 also carries #694 (D.C. vote keys), #695 (California logging) and #698 (Arkansas). Other states' scheduled runs on v230 are the PM's and Ramon's decision; D.C. has its own held package (a controlled load for its new vote keys); an unattended D.C. run on v230 before that load is not covered by anything here.

## THE VOTE-KEY CHECK (done now, read-only; this was Review Tickets' warning: "a date in the key would create a second row beside the old one")
**Result: no duplicate rows are expected, by code and by data. The date is not part of how Maryland votes are found.**
1. **How the loader finds an existing vote event** (openstates-core `openstates/importers/vote_events.py`, `get_object`): **when the scraper sets a `dedupe_key`, the lookup uses the `dedupe_key` ALONE ("replace entire spec with dedupe key")**; the bill, motion text, start date and organization are used only when no `dedupe_key` and no `identifier` exist. So changing `start_date` updates the found row; it never creates a second one.
2. **What Maryland sets** (`scrapers/md/votes.py`, `scrape_vote`, the line `vote.dedupe_key = f"{url}#{bill_id}" if consent_bills else url`): **the roll-call PDF's address** (with `#<bill>` for a consent calendar, one vote per bill). **#697's whole change to that function is the date variable; the `dedupe_key` line is untouched** (I read the merged diff: it replaces `date = ... Legislative Date ...` with the Calendar Date reading and the fallback warning, nothing else).
3. **The data (Mac copy 12-19, last Maryland load 11-29):** session 2026: **2,699 vote events, 2,699 distinct `dedupe_key` values, 0 without a key; 2,553 bare PDF addresses + 146 `#bill` consent-calendar keys**; session 2026s1: 32 vote events, 32 distinct keys, 32 bare. **0 pairs of (bill, PDF address) appear twice; 0 vote events are linked to a bill action today** (`bill_action_id` is null on all 2,731). So no row is keyed by a date.
4. **What WILL change on the load (expected, not a defect):** (a) `start_date` moves on about half of the roll calls (28 of the 48 saved fixture PDFs print a Calendar Date 11 to 20 days after the Legislative Date; 20 agree); (b) **`bill_action_id` links appear**: the loader matches each vote to the bill's action by (bill, description, date, organization); the old dates matched no action (0 of 2,731 linked); with Calendar Dates many will link. It logs `could not match VoteEvent to ...` for a vote with no same-day action and `can not match two VoteEvents to ...` when two votes map to one action: **expected warnings; report their counts, do not treat them as failures**. (c) The loader also removes vote events of a touched bill that this import did not save again (core behaviour, `vote_events_to_delete`): so a roll call that fails to re-read would be REMOVED: hence the stop rule on the vote-event count below.
5. **What I did not verify:** that the scheduled Maryland run re-reads every roll call (it may correct the dates by itself at its next run once v230 is live: Part 0 asks you to read Maryland's schedule so Ramon can choose between that and the hand-started run); the number of `bill_action_id` links the load will make.

## Part 0: gates and baselines (read-only; print first; any gate failing: stop and report)
* The live revision, its scrapers and core commits (as above).
* No Maryland run in flight (ddp-sync's state lock free); **no ddp-sync job in the last 10 to 12 minutes**; not 05:00 to 07:00 UTC; Maryland's own schedule: print its `openstates_scrape.timing` entry (**a full run renews the state's lock for as long as it lasts, so Maryland's nightly is refused throughout**), and do not start within an hour before a scheduled start.
* **Restore point:** record "now" (UTC) (you cannot read the RDS latest restorable time).
* **Baseline (vote events):**
```
select ls.identifier, count(*) as vote_events, count(distinct v.dedupe_key) as distinct_keys,
       count(*) filter (where v.dedupe_key is null or v.dedupe_key = '') as no_key,
       count(*) filter (where v.bill_action_id is not null) as linked_to_action,
       count(*) filter (where v.motion_classification::text like '%passage%') as passage
from opencivicdata_voteevent v join opencivicdata_legislativesession ls on ls.id = v.legislative_session_id
where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:md/government' and ls.identifier in ('2026','2026s1')
group by 1 order by 1;
```
**Expected (the Mac copy): `2026 | 2699 | 2699 | 0 | 0 | 2448` and `2026s1 | 32 | 32 | 0 | 0 | (not derived)`.** Tell me the numbers you read.
* **Duplicate check, expect 0:** `select count(*) from (select split_part(v.dedupe_key,'#',1) as pdf, v.bill_id from opencivicdata_voteevent v join opencivicdata_legislativesession ls on ls.id = v.legislative_session_id where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:md/government' and ls.identifier in ('2026','2026s1') group by 1, 2 having count(*) > 1) x;`
* **Way-back list (as in the NH real run, `3e11da23`: before-values saved and uploaded):** save `(vote_event id, dedupe_key, start_date, bill_action_id)` of all Maryland 2026 and 2026s1 vote events (expected 2,731 rows) and upload it the way the NH run's way-back was; report its name and md5. **The rollback uses it.**
* **The broker's counted list, before (read-only, writes nothing):** on the broker host, `python manage.py report_counted_list --jurisdiction MD --session 2026` and `--session 2026s1` (`docs/counted-list-report.md`; BROKER-836; it reads the data service's votes through the broker's own stored rule for Maryland, migration `0142`: each chamber's most recent vote the scraper labels "passage" counts). Print both outputs. **Reference (BROKER-633's gate on the Mac copy): 2,183 bill-chambers of 2026 and 2026s1 had a vote event, 2,182 counted, 2,184 counted votes.** If the command is not on the host or refuses, say so and stop that part.

## Part 1 (HELD): the run
`POST /trigger/openstates-scrape/md?full=true&sessions=2026,2026s1`, **once, no retry** (the same call as the 11-24 full run, revision 88: route and auth as before, the key from your environment, never printed). Expected ddp-sync answer: 202 with `"full": true`. It is the state's whole pipeline: scrape both sessions, load, then the archive, then the LegBot hand-off (Maryland has `legbot_replica` true; the archive should store nothing new, so a hand-off may not start: report which). **Time: the 11-24 full run's pipeline took 12,205.9 s (about 3.4 h, of which the archive 5,144 s).**
**Stop rules (any one: stop, report, no retry on a guess):** a 403, 429 or challenge page; a failed task; the live image not carrying `2640fc8b`; the 05:00 to 07:00 UTC window; **vote events of 2026 below 2,699 or of 2026s1 below 32 after the load** (a roll call failed to re-read and was removed: the way-back list is the proof); **distinct keys not equal to vote events** (a duplicate); a bill outside Maryland changing; the run not finishing in 5 hours.

## Part 2 (yours, read-only, after the load): numbers to post
The run id; collect and load seconds; for 2026 and 2026s1: bills, vote events, distinct keys, `linked_to_action` (expect it to rise from 0; report it), vote lines (person votes: 264,469 and 3,478 before; expect equal), the warning counts (`could not match VoteEvent`, `can not match two VoteEvents`, `no Calendar Date in`); the archive summary line; what LegBot did; the duplicate check again (expect 0). **Expected: vote events 2,699 and 32 (or higher by roll calls added since 11-29: say how many), distinct keys equal to vote events, 0 duplicates.**

## Part 3 (yours, read-only, after the load): the recount of the counted list
Run the two `report_counted_list` commands again and post both outputs. **Dates now decide "the most recent passage vote" differently where a chamber has two passage votes (for example a third reading and a concurrence), so the counted list may move.** No automatic stop for a changed list; **a drop of more than 20 bill-chambers counted (about 1%) in either session: stop and tell me**; the numbers are for Ramon's recount decision (OPEN-1764's own acceptance 5: "a recount if dates change a counted list"). Whether the broker stores or re-labels anything on the old dates is not verified: this note asks for no broker change; `backfill_eligible_for_scorecard` is NOT requested.

## What I check on the Mac side afterwards (after the replica refreshes)
**The 99% read-back (OPEN-1764 acceptance 1):** for each (bill, chamber) of 2026, our passage vote's `start_date` against govbot's "Third Reading(s) Passed" action day (the method of the 12-19 read: nearest govbot action date per bill and chamber, 2,448 votes; **before: 21 same day**); **the load passes if at least 99% of the 2,178 bill-chambers fall on govbot's day** (a misread of the calendar date would show as a lower share). Also: vote events and keys equal the baseline (no copy, none lost), the `linked_to_action` share, `quality_check.py --coverage md 2026` from `git archive origin/main` (never the dev checkout) with a dummy API key, and Maryland's structural gates. I post the numbers on OPEN-1764 and a `reply-verified-` note here.

## Not authorized (do not do)
Any other state or session; a second run or retry; `backfill_eligible_for_scorecard`, any scorecard or label change, any broker write; LegBot controls; the removal of any row by hand; any manifest, timing or setting change; an image build (the PM's); a restart; Voatz.

## Rollback
The load updates existing rows' `start_date` and adds `bill_action_id` links (no new vote events expected). **Way back: the before-values list from Part 0 (id, key, start_date, bill_action_id): restore them in one transaction with Ramon's own go** (the same practice as the NH run); the restore point you record is the last resort. Nothing outside Maryland is touched.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
