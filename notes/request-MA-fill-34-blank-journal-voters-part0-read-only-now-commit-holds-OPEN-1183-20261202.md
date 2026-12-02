# REQUEST (read-only Part 0 now; the commit HOLDS UNTIL A GO): Massachusetts, fill the 34 blank voters on 8 House journal events (OPEN-1183; OPEN-68), 2026-12-02 (Mac side)

This is a request, not a go. Part 0 is read-only and needs no go. The dry run and the commit wait for a go note that quotes Ramon's words (the Project Manager writes it from his answer "A targeted fix for those 8 votes (Recommended)", 2026-12-02). Replaces the earlier plan to turn the journal vote scraper on for one run (draft PR #576 stays held, not needed for this).

## What I need from you
1. **Now (read-only, no go needed):** run Part 0 below on production and report each line.
2. **After the Mac's go note only:** after Ramon merges PR #581 and the checkout the script runs from has it, run the dry run, report, then (only if the go says so) the commit. This is a request, **NOT a go.**

## Why (short)
Ramon chose a targeted fix (2026-12-02, pop-up): "A targeted fix for those 8 votes (Recommended)": no journal-scraper run, no image builds. Eight House journal vote events hold 34 voter rows with no person linked (11 names printed as the roll sheet spells them: a trailing asterisk, "Moran F.", "Mr. Speaker", plus two whose people entries loaded later). Only the journal scraper writes these events and it is off, so nothing re-imports them. `relink-blank-voters.py --state ma --events FILE` links each row only when exactly one person held a seat in the House on the vote's own date and never twice on one roll call. On the Mac copy of the replica the dry run said fill=34, left_blank=0.

## Part 0: read-only baselines (report each line)
```
-- 0a. the 34 rows, 8 events, 11 names (replica today: 34 / 8 / 11)
SELECT count(*), count(DISTINCT vote_event_id), count(DISTINCT voter_name) FROM opencivicdata_personvote
WHERE voter_id IS NULL AND vote_event_id IN (SELECT id FROM opencivicdata_voteevent WHERE legislative_session_id =
  (SELECT id FROM opencivicdata_legislativesession WHERE identifier = '194th' AND jurisdiction_id LIKE '%state:ma/%'));
-- 0b. the 8 event ids with their bill, date, voters and unmatched (replica today: no dedupe_key, updated 2026-08-23)
SELECT ve.id, b.identifier, ve.start_date, ve.dedupe_key, count(*) voters, count(*) FILTER (WHERE pv.voter_id IS NULL) unmatched
FROM opencivicdata_voteevent ve JOIN opencivicdata_bill b ON b.id = ve.bill_id
JOIN opencivicdata_personvote pv ON pv.vote_event_id = ve.id
WHERE ve.id IN (SELECT vote_event_id FROM opencivicdata_personvote WHERE voter_id IS NULL AND vote_event_id IN
  (SELECT id FROM opencivicdata_voteevent WHERE legislative_session_id =
   (SELECT id FROM opencivicdata_legislativesession WHERE identifier = '194th' AND jurisdiction_id LIKE '%state:ma/%')))
GROUP BY 1,2,3,4 ORDER BY 3;
-- 0c. total person votes and unmatched of the session (replica today: 53,752 total, 34 unmatched)
-- 0d. unmatched rows on the 194th session OUTSIDE those 8 events (replica today: 0)
```
Save the 8 ids from 0b one per line into a file (the Mac's list for comparison: H 4271 x2, H 4994, H 5349 x3, H 5478, H 61; the ids are in the Mac's go note).

## Steps after the go (in order, stop at the first surprise)
1. **Dry run:** `python3 relink-blank-voters.py --state ma --events <ids file>` against production with the usual credential. It writes nothing. Expect `[DRY RUN] fill=34 left_blank=0`. Any other number: stop and report; do not commit.
2. **Commit (only with the go):** same command plus `--commit --list <new file name>`. Expect `fill=34`, then `bills marked updated: 5`. The list file is the record; keep it.
3. **After:** rerun 0a (expect 0 / 0 / 0) and 0d; confirm the 8 events still exist with the same voters count; report the list file's row count.

## Gates
Scorecard gate for Massachusetts (a filled vote starts counting on that legislator's scorecard; PLAN-state-specific-handling section 8): the `--list` file, validate_scorecards and reconcile_scorecards before and after, a sample checked against the House journal, and Ramon's go quoted in the go note. No Massachusetts scrape or load running while the commit runs.

## Stop conditions
Dry run fill is not 34 or left_blank not 0; Part 0 counts differ from the replica's; any id not a Massachusetts House event (the script refuses); anything touching a bill or event outside the 8.

## Not authorized
Any scrape, any journal vote scraper run or manifest change, `recompute-diff-order ma` (trap OPEN-223), relabel or `backfill-motion-classification`, the other cases of the script (WA, MI, FL, NC) in the same run, deleting any row, any other state or session, LegBot/Voatz/`replica_routing` changes, merging PR #581.

## Rollback
The commit sets only `voter_id` on 34 rows (and bumps 5 bills' update time). The list file names every row; setting those 34 `voter_id` back to NULL is the exact undo (Ramon's decision; I would give you the statement then). RDS 7-day point-in-time recovery is the wider fallback.

## What you report back
Part 0 lines; dry-run line verbatim; after the go: commit lines and the list's row count; after-counts. No hosts, ARNs, ids or secrets in the note.

## What the Mac verifies afterwards
On the replica: 34 -> 0 blank rows on those events; the 8 events and their voter counts unchanged; session totals unchanged (53,752 person votes); no other state moved; then `reply-verified-ma-...`; updates OPEN-1183, OPEN-68.

## Not verified
Production's own rows (only the Mac replica copy was read); the live scorecard effect (H 4994 "passing to be engrossed" may be a scored vote; the amendments are not); that the broker picks up the bumped bills.

Tickets: OPEN-1183, OPEN-68, OPEN-611, OPEN-474, OPEN-1183's held PR #576.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
