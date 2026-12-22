# REQUEST (NOT A GO: it holds for a GATE and then for Ramon's own words): North Carolina, refusals to concur stop counting: one NC re-import on v234, then the re-measure. OPEN-1795 (reverses OPEN-920), BROKER-616. State Specific Handling, 2026-12-22

**Prod must not start on this note: each step needs Ramon's OWN words in your session, quoted in a go- note naming the step.**

## What I need from you
1. **Nothing to run now.** Read this note and tell me, read only, the answers to the three questions in "Part 0" (they cost a look, not a run).
2. **Do NOT start the re-import, and do not ask Ramon for it, until BOTH of these are true:** (a) **BROKER-616's North Carolina counted-vote list has been re-approved by Ramon** after this label change (the GATE below; I will post `reply-` or a PM relay saying it is done); (b) Part 3's ordering (the ddp-sync rebuild) is done. Only then, with a go note quoting Ramon's own words for the re-import: Part 1 (the one re-import), then Part 2 (read-back).
3. The re-measure of the counted list (the broker's read) is the broker side's step, with its own request; it is named here only because it follows.

## Ramon's words (quoted exactly)
**Ramon, 2026-12-21, at the keyboard, /ask-me: "Refusals stop counting (Recommended)".** (As recorded in OPEN-1795's description and the review comment on OPEN-570; it adopts reading A of the Online Services page on the North Carolina concurrence vote.) **This REVERSES the OPEN-920 rule** (Ramon, 2026-11-26: "Approve; count refusals in both chambers", which labelled the House's "M11 Not Concur" so refusals count) **and removes OPEN-926's vote-direction flag** (a House yes on "M11 Not Concur" read as against the bill, his 11-26 "Read it as against the bill"), because a refusal is no longer a vote on the bill at all. His words say what the rule is; **they are NOT a go to prod**: the re-import and the later re-measure each still need his own words in your session.

## The GATE: BROKER-616 re-approval (before any re-import is requested for production)
BROKER-616 (North Carolina scorecard rules, migration 0131, live since the 11-27 release) was approved on the OPEN-920 basis: Ramon approved the counted list on 2026-11-26 with refusals counted in both chambers. After the labels change the list changes (expected counted bill-chambers **712 -> 711**; the 12 bill-chambers below), so **the list must be re-approved by Ramon before North Carolina's votes are re-labelled in production**, and the NC switch-on is still a separate go with the three checks (`backfill_eligible_for_scorecard --jurisdiction NC --fresh-responses`, `validate_scorecards --jurisdiction NC --all` in both forms, `reconcile_scorecards --jurisdiction NC`). **I (State Specific Handling) will ask Ramon for that re-approval through the PM; this note does not ask it of you.** Until I post that it is given, this note is only information. (BROKER-616 also still holds Ramon's open decision on the 12-11 concurrence re-check; I do not know whether it is settled, and it does not change what the labels do.)

## Why, in plain words
In North Carolina a refusal to concur (the House's "M11 Not Concur"; the Senate's FAILED "Motion 9 To Concur") only sends the bill to a conference committee: it is not a vote on the whole bill. Scrapers #714 (merged `db7c59d7`, in image v234) removes the `passage` label from them; accepted concurrences and everything else are unchanged. The stored labels change only when North Carolina's bills are scraped and loaded again.

## What changes (counts; Mac replica 12-22, vote events of North Carolina 1,517, person votes 132,638)
| Text | Chamber | Result | Events | Now | After |
|---|---|---|---|---|---|
| `M11 Not Concur` | House | pass (a yes means refuse) | 24 | passage | none |
| `R2 Ruled Mat'l M11 Not Concur` | House | pass | 1 | passage | none |
| `Motion 9 To Concur` | Senate | fail | 17 | passage | none |
**42 events lose `passage`: passage-labelled NC events 945 -> 903** (my read of the Mac copy; vote events stay 1,517, person votes 132,638). Accepted concurrences stay passage (`Motion 9 To Concur` passed 28, `... House Amend` 3, `Third Reading Motion 9 To Concur` 2, `M11 Concur` and its forms). The 25 House events that today carry `ddp_yes_is_against` (24 + 1) should lose that mark. **My expectation, not verified:** that a re-import replaces vote-event labels and extras; if the extras survive, the label is still right and I will say what to read.
**The 12 bill-chambers where a refusal is the chamber's latest passage-labelled vote** (so the counted list moves): House HB 198, 301, 328, 356, 434, 832, 936 (each falls back to the House's own earlier Second Reading); Senate SB 403, 423, 488, 528 (fall back to the Senate's earlier Second Reading, pass) and **SB 69 Senate, which ends with no counted vote**. Counted list **712 -> 711** is the broker's measure (its eligibility rules, not only the label): neither I nor the scraper tests could verify it; only the broker read after the re-import can.

## The code (full shas)
**Image `v234`** = `ddp-scrapers:231` / `ddp-scrapers-db:158` / `ddp-scrapers-ca:121` (built 12-22 by the PM): core `20c48db1477745617118789f18d29837312bf17d`, **scrapers `9f87bc78156dd8db339bd122beada79887d83f04`, which contains #714 (`db7c59d7`)**; ddp-open-states main `2ab7622e`. (v233 was built from scrapers `b9c38720`, BEFORE #714: a re-import on v233 or older would not change the labels.) **Please prove it from the image** (the container's `scrapers/nc/bills.py` holds `SENATE_CONCURRENCE`, and the nc block of `motion_classification.yaml` has no `yes_is_against` entry); the scrapers sha is from the scrapers main head before and after the build, not read from the image (PM note).

## Order (answers to "must the api-v3 / ddp-sync rebuild come first?"): YES, ddp-sync, before the re-import
* **The labels come from the scraper**, in the Fargate task on v234: that needs only the image.
* **But the load into the database runs in ddp-sync, on ddp-sync's own core** (the 11-24 notes: "the load will run on ddp-sync's core"). Today EC2's ddp-sync is on an older core than `20c48db1`. A re-import of NC on the old loader would store NC's sponsors without the chamber tie-break (OPEN-1792, core #365) and without the sponsor-word rule, and so would undo the effect of OPEN-1792's tool on the re-imported bills. **So the ddp-sync rebuild on core `20c48db1` (with `DDP_CORE_SHA` / `DDP_SCRAPERS_SHA`, SYNC-180/188) must come BEFORE the re-import. That is my inference from how the loader works, not a test.** The two api-v3 copies are not needed for the labels to be stored; they matter for the website reading new stored data under the same core (the v234 core-pin drift check fails until both api-v3 copies are rebuilt: RUNBOOK "api-v3 release"). **The rebuild is its own separate ordering step with its own go and its own request, shared with OPEN-1791, 1792 and 1794; not asked here.**
* Also: OPEN-1792's tool (`sponsor-chamber --state NC`) may run before or after the re-import, never during an NC load.

## Part 0 (read only): three questions
1. **How was the 11-28 NC re-import launched, and what is the exact call for this one?** (The earlier note read: a call from inside the ddp-sync container to the scrape trigger for `nc` with `full=true` and the sessions, answered 202 with `"full": true`.) For this one I expect: **`POST /ddp-sync/v1/trigger/openstates-scrape/nc?full=true&sessions=2025,2025E1`**, with the service's own key (never printed), **once**. **The session list is my reading from the Mac replica (NC holds only 2025 and 2025E1 votes); confirm it from NC's manifest entry and the current sessions, do not trust mine.**
2. **Does a North Carolina scrape chain the archive, LegBot, search refresh or embedding on its own?** (NC embedding is switched on since the 12-15 manifest.) A full re-import moves many bills; say which follow-on steps it starts and how many bills' `updated_at` it moves, so Ramon is told before he decides.
3. Baselines below.
```sql
-- NC vote events carrying passage, and the extras mark.  Mine: 945 of 1,517 | 25
select count(*) filter (where ve.motion_classification @> ARRAY['passage']),
       count(*) filter (where ve.extras->>'ddp_yes_is_against'='true'), count(*)
from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:nc/government';
-- The three refusal shapes.  Mine: M11 Not Concur pass 24 | R2 Ruled Mat'l M11 Not Concur pass 1 | Motion 9 To Concur fail 17 (all passage today)
select ve.motion_text, ve.result, ve.motion_classification::text, count(*)
from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:nc/government' and ve.motion_text ~* 'not concur|to concur' group by 1,2,3 order by 1,2;
-- NC bills 2,347 | sponsorships 26,208 | person votes 132,638 | vote events 1,517
```

## Part 1: the one re-import (ONLY after the gate, the rebuild, and Ramon's own words naming it)
**Gates:** the BROKER-616 re-approval posted; the ddp-sync rebuild done and read back; the image proof above; **no NC scrape, load, archive or other ddp-sync job in flight and none in the last 10 to 12 minutes; 0 running scraper tasks for NC; the NC S3 locks released**; away from **05:00 to 07:00 UTC** and from NC's scheduled scrape/archive start (weekly default Sunday 02:00 UTC; the nightlies WA 02:30, USA 03:00, PA 04:00); a restore point recorded ("now", UTC); the Part 0 fingerprints (counts and md5 of NC's bills, versions, actions, sponsorships, vote events, person votes; same fingerprint of every other state) kept.
**Run:** the single call from Part 0 item 1, once; `describe-tasks` shortly after: it must show **`ddp-scrapers:231` (v234)** (ECS takes the latest active revision). Report the run ids, times, the printed result counts.
**Stop (no retry, no second attempt; report):** the task on any revision other than 231; a failed run; a traceback; the scrape's result not equal to NC's 2,347 bills and 1,517 vote events (a different count needs me before anything else).

## Part 2: read-back (read only)
**Expected after the load:** vote events **1,517**; bills **2,347**; person votes **132,638**; **passage-labelled NC events 945 -> 903**; the three refusal shapes **all unlabelled** (24, 1, 17), accepted `Motion 9 To Concur` passed 28 still passage; `ddp_yes_is_against` **25 -> 0** (if it stays 25, report: the label is right, the mark survives); sponsorships 26,208; every other state's fingerprint equal. **Stop and report** on any other count.
**Not part of this request:** the scorecard recount (`backfill_eligible_for_scorecard`, both `validate_scorecards` forms, `reconcile_scorecards`; expected counted list 712 -> 711) and NC's switch-on: the broker side's own request and Ramon's separate go.

## Rollback
There is no undo for a re-import. The way back would be a re-import on the earlier image (v233, which carries OPEN-920's rule), a separate go with Ramon's own words, and I would not ask it without a reason. The restore point is recorded as the coarse fallback.

## What I check on the Mac afterwards (read only)
The Part 0 queries once the replica catches up: 945 -> 903, the 12 bill-chambers' latest passage-labelled votes now the earlier Second Reading (SB 69's Senate none), NC totals equal, other states equal. Then I post `reply-verified-nc-refusals`, and the broker side re-measures.

## Not authorized by this note
Anything before the BROKER-616 re-approval and the ddp-sync rebuild; the re-import without a go note quoting Ramon's own words; a second re-import; any other state; the NC archive, LegBot, search or embedding as a separate step; the scorecard recount or NC's switch-on; the undo; the rebuilds (separate request and go). Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
