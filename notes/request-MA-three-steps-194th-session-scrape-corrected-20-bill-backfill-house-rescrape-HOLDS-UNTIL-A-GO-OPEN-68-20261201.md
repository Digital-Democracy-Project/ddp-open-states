# Request (HOLDS UNTIL A GO): Massachusetts, Ramon's three steps in order: (1) the 194th-session scrape, (2) the corrected-20 apply, (3) the House re-scrape that clears the 34 old House vote rows. 2026-12-01 (Mac side; OPEN-68, OPEN-536, OPEN-921 to OPEN-924, OPEN-571, OPEN-609)

Posted on ddp-open-states' `notes/ops-handoff`: the commands are a ddp-sync trigger (`POST /ddp-sync/v1/trigger/openstates-scrape/ma`) and `backfill-motion-classification.py` (a ddp-open-states script), and the data is ddp-open-states data. Nothing here touches the broker.

## What I need from you
1. **Part 0 (read-only, do it first, no go needed):** read the five Massachusetts facts in Part 0 and report them. They decide whether Parts 1 and 2 still have anything to do. **My reading, from the Mac replica and your own notes, is that Parts 1 and 2 are already DONE** (details below), so I am asking you NOT to repeat them unless your Part 0 reading differs.
2. **Part 3 (the House clean-up of the 34 old rows): I cannot give you a command yet.** A full Massachusetts scrape does not touch those rows (measured below). Part 3 holds for a ticketed way to do it; this note says what I measured and what it needs.
3. Report back as listed under "What you report".

## What Ramon said (Slack, 2026-12-01 14:57:57 EST, to the question about the three Massachusetts steps)
"Yes, all three in that order." The three he was asked about: the 194th-session scrape, the corrected 20-bill apply, the House re-scrape that clears the 34 old rows. **This note is a request. It is NOT a go.** A go note (`go-...`) from the Mac quoting his words follows, only for the parts that are still needed after your Part 0 reading. **The go covers only these three steps and nothing else:** no other state, no other session, no `recompute-diff-order` (see "Not authorized").

## Why this note changes the plan (measured, read-only, Mac replica `openstates_rds_repl_20260911`)
The OPEN-68 ticket text I started from said "applying the corrected 20 and the 194th scrape wait on Ramon's go". That line is stale. Your notes show:
* **Corrected 20 applied:** checkpoint `1faed54` (11-28 00:48 UTC): `Done. Updated 20 records.` (16 passage to none, 3 amendment to none, 1 none to passage, H 4692), then a dry run `Would update 0 records`; undo list `ma-motion-committed-v100-20261128.csv` saved on your host. The "corrected 20" is a list of **vote motion labels** (`backfill-motion-classification.py --apply-list ... --expect 20`), not a run of `backfill_eligible_for_scorecard`. (Massachusetts has no tracked bills and no Voatz organization, so a scorecard backfill would change nothing; not verified on production.)
* **194th full scrape done:** first try 11-28 00:49 failed on a connect timeout (`0754059`); the full run `ma-492b42ee30ea` finished 11-29 18:04:31 UTC (15.4 h, `e841e26`), its archive was triggered 18:42:51 with the LegBot hand-off (lost at a Mac restart 11-30 01:45, `0851574`); a second run `ma-2fa08de42ce6` loaded 12-01 12:35:14 UTC (`8cff3b3`, 20,354.6 s, `unmatched_voter_check ... new_names=11`).
* **Mac replica today (session 194th):** votes **530**; **passage 214, amendment 0, unlabelled 316** (the numbers the corrected 20 should give: 232 to 214, 3 to 0, 295 to 316); **510 votes carry a roll-call number** (was 0; expected about 510); bills **11,992**, newest bill update 2026-12-01 12:34:27 UTC; newest vote update 2026-11-29 18:04:30 UTC. The replica lags production, so Part 0 asks you to read the same on production.
* **The 34 old rows are still there and a full scrape did not touch them:** 34 unmatched voter rows on **8** House vote events, 11 distinct names, all with `created_at` and `updated_at` 2026-08-23, no `dedupe_key`, no roll-call number: H 4271 (two amendment votes, 2025-07-16), H 4994 ("On passing to be engrossed", 2026-01-28), H 5349 (amendment #15, Consolidated Amendments A and B, 2026-04-08), H 5478 (amendment, 2026-06-04), H 61 (amendment to H.58, 2025-02-25). Each of those five bills has **only** that one set of events, so the full scrape did not write a second copy either: those votes come only from the separate House **journal** vote scraper (`MAVoteScraper`, `scrapers/ma/votes.py`), which the manifest keeps off (`scrape.votes_scraper: false`, OPEN-592; Ramon 2026-11-16: it stays off because turning it on would undo OPEN-568's paper-group hold-back). OPEN-571's comment 20587 (11-16) found the same thing for the earlier 42 rows and Ramon chose "Leave them" then; on 12-01 he asked for them cleared.

## Part 0. Read-only reads on production (no go needed; report each line)
Use the same database you used for `7d80e6c` item 3. Reads only.
```
-- 0a. votes and labels of the 194th (expect 530 / 214 / 0 / 316 if the corrected 20 and the full scrape are live)
SELECT count(*) AS votes,
  count(*) FILTER (WHERE 'passage' = ANY(motion_classification)) AS passage,
  count(*) FILTER (WHERE 'amendment-passage' = ANY(motion_classification)) AS amendment,
  count(*) FILTER (WHERE cardinality(motion_classification) = 0) AS unlabelled,
  count(*) FILTER (WHERE extras ? 'house-rollcall-num' OR extras ? 'senate-rollcall-num') AS with_rollnum,
  max(updated_at) AS newest_update
FROM opencivicdata_voteevent WHERE legislative_session_id = 'b0915394-6ecb-44ab-90e8-4b88586db235';
-- 0b. the old rows (expect 34 rows, 8 events, 11 names, all updated 2026-08-23)
SELECT count(*), count(DISTINCT vote_event_id), count(DISTINCT voter_name) FROM opencivicdata_personvote
WHERE voter_id IS NULL AND vote_event_id IN (SELECT id FROM opencivicdata_voteevent WHERE legislative_session_id = 'b0915394-6ecb-44ab-90e8-4b88586db235');
-- 0c. bills (expect 11,992 or more)
SELECT count(*), max(updated_at) FROM opencivicdata_bill WHERE legislative_session_id = 'b0915394-6ecb-44ab-90e8-4b88586db235';
```
* **0d. The motion backfill dry run, from the image's rules, NOT the stale nested checkout** (your `7d80e6c` and `1faed54` method: a temporary copy pointing at ddp-sync's `/opt/openstates-scrapers`): the same dry run you ran 11-28 (`Processing 530 vote events ... Would update N records`). **Expected N = 0.** No `--commit`, no `--apply-list`.
* **0e. The Massachusetts run state:** is any Massachusetts task or pipeline lock running now (archive `ma-archive-87b3c522561c` from 12-01 12:35, LegBot hand-off)? Report the archive's end line (it was not posted yet in `8cff3b3`).

## Part 1. The 194th-session scrape. **Expected: already done; do not run.**
Only if Part 0a shows `with_rollnum` below about 500 or `passage` not 214 (the scrape's work is NOT live on production), this part applies. The sanctioned path (the only one; the prod agent cannot launch ECS, ddp-sync's trigger does):
```
POST /ddp-sync/v1/trigger/openstates-scrape/ma?full=true&sessions=194th        (as at 00:49 UTC 11-28: 202, "full": true)
```
How earlier runs were triggered: this exact call 11-28 00:49 (`1faed54`), the 11-02 one-shot `POST .../openstates-scrape/ma` (`update-ma-launched-once-under-24h-limit-20261102`, run `ma-d2c298dde063`, 24 h wait limit). Limits to respect: manifest `timeout_s` 57600 (16 h); Fargate wait `fargate_max_wait_s` 86400 (24 h); the 11-01 run hit the 12 h limit (OPEN-476/ the 11-01 update), the 11-29 run took 15.4 h; OPEN-609's incremental catch-up record is **dormant** (`full_walk: false`, `start_filter: false`: every run walks all ~11,900 bills), so budget 15 to 16 h and do **not** restart ddp-sync while it runs (a restart cost the 11-29 LegBot hand-off). The Massachusetts connect timeouts (OPEN-887) were a Fargate-address problem on 11-28 00:49 and were fine on 11-29; if the first request times out again, **stop and report; do not retry on your own** (Ramon's rule).
Gates before any launch: no Massachusetts lock or task (0e); not within 20 minutes of a nightly start (**WA 02:30, US 03:00, PA 04:00 UTC**) and **not within 20 minutes of Sunday 02:00 UTC**; **no other state or session** in the same call (`sessions=194th` only); ddp-sync healthy; the Part 0 reads reported and agreed by the Mac.
Rollback: a failed run loads nothing (11-28: "nothing loaded"). Restore point: record "now" before launch (you cannot read the RDS restorable time).

## Part 2. The corrected-20 apply. **Expected: already applied (`1faed54`); do not run.**
Only if 0d reads `Would update 20 records` (16 passage to none, 3 amendment to none, 1 none to passage for H 4692 "Resolutions adopted"): run, from the image's rules (temporary copy, not the stale nested checkout): `backfill-motion-classification.py --apply-list <the corrected 20 rows> --expect 20 --list <committed list>`; stop and report if it does not read exactly 20 with that composition. Rollback: `--undo` with the saved list. **Never apply before Part 1 finishes and never at the same time as a scrape.** If 0d reads 0 (expected), nothing to do.
There is no `backfill_eligible_for_scorecard` step for Massachusetts: no tracked bills. If you read otherwise on production, say so.

## Part 3. The House re-scrape for the 34 old rows. **HOLDS: no sanctioned command exists yet.**
What was measured (above): the 8 House events are journal votes that only `MAVoteScraper` writes; `?full=true&sessions=194th` rewrote 522 of the 530 events and left these 8 alone. A forced full run again would repeat that. Options, none of them mine to choose:
* **(a)** a ticketed, one-run switch of `scrape.votes_scraper` to true for the 194th House (a manifest change plus a run; it must not undo OPEN-568's hold-back, so the Mac must first measure what the journal scraper would write beside bills.py's votes: duplicates or not);
* **(b)** a targeted name-fix tool for those 8 events (a fix ticket; nothing exists);
* **(c)** leave them (Ramon's 11-16 choice; the 12-01 alert then stays at 11 names).
**Ask of the Onboard session:** put (a), (b), (c) to Ramon with this evidence, because "Yes, all three" was answered on the stale premise that a House re-scrape would clear them. Expected effect of (a) or (b) once built: unmatched rows on these 8 events fall from **34 to 0 or to the few names the people file cannot resolve** (the Mac measures on the replica; "Howard" 4 and "Gómez" 8 were fixed in the people file by OPEN-1170 and "Mr. Speaker" 8 by the manifest, OPEN-1169, both closed 12-01); total stored votes stay **530**; no pass/fail result changes. This part holds until a go note that names the chosen option.

## What you report back (after Part 0, and after any part that runs)
Part 0 lines 0a to 0e as measured; for any part that runs: its run name and times, `Done`/`Would update` lines verbatim, counts for votes, passage, amendment, unlabelled, with_rollnum, unmatched rows, and whether any other state or session ran. No hosts, ARNs, ids or secrets.

## What the Mac verifies afterwards
On the replica (after it catches up): votes 530 before and after; passage 214, amendment 0, unlabelled 316; 510 with a roll-call number; unmatched rows 34 to the Part 3 figure; bills unchanged or higher; no other state's counts moved; then `reply-verified-ma-...`. The Mac then closes or updates OPEN-176, OPEN-68 and OPEN-536 lines.

## Windows to avoid
Within 20 minutes of the nightly starts (WA 02:30, US 03:00, PA 04:00 UTC) and of Sunday 02:00 UTC; one Massachusetts run at a time (a second trigger answers 409).

## Not authorized
Any scrape of another state or session; any `?full=true` without the explicit `sessions=194th`; **any `recompute-diff-order ma` (known trap OPEN-223; the 11-15 one is done and a rerun can mislabel)**; refreshing the stale nested `openstates-scrapers` checkout during these steps; `replica_routing`, `search_refresh`, `embedding` or Voatz changes for Massachusetts; a LegBot re-run (the 33 changelog failures and the lost hand-off are a separate Ramon decision); turning `votes_scraper` on; any retry of a failed scrape on your own.

## What I did not verify
Production's own counts (Part 0 asks); whether the 12-01 run `ma-2fa08de42ce6` was a full or an incremental walk; why bills.py does not yield the 8 journal votes (read from the data, not from a run); that Massachusetts has no tracked bills on production; the Massachusetts archive's end line.

Tickets: OPEN-68, OPEN-536, OPEN-921 to OPEN-924, OPEN-571, OPEN-609, OPEN-887, OPEN-223, OPEN-1169, OPEN-1170.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
