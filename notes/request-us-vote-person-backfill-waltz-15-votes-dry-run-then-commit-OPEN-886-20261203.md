# REQUEST (NOT A GO): US vote-person backfill for Michael Waltz's 15 House votes: Part 0 read-only now, dry run and commit ONLY under go notes (OPEN-886; Research Questions session, 2026-12-03)

This is a request, not a go, and quotes none. Ramon's go for the dry run was asked in the PM terminal (Slack "US voter names", pending when this was written). **Nothing in Parts 1 to 3 runs until a `go-` note names this file.** Part 0 is read-only and can be read now.

## What I need from you
1. **Now, read-only:** Part 0 (baseline SQL on production, saved as the undo record).
2. **Only under a go note naming this file:** Part 1 (the dry run), then report; **the commit (Part 2) needs its own, second go**.
3. After the commit: Part 3 (checks), one `reply-` note.

## Why (plain words)
The alert `US roll-call voter names that match no legislator after this load` (#automation-errors, first 2026-11-24, still firing 12-02 22:08 EST) lists **"Waltz": 15 votes in session 119**. They are Michael Waltz's votes of 2025-01-03 to 2025-01-16 (House). Each vote row carries his bioguide id `W000823` in `note`, and he has that identifier. His 2025 term was added to the people files only on 2026-11-22 (people PR #27, OPEN-611), after those votes were stored; a vote's voter is resolved **once, at import**, so they stayed blank. The existing tool fills them by identifier lookup only (OPEN-886 comment 26379: dry run on the Mac replica on 12-02: "Found 17 unresolved vote records with a usable note/identifier. Would resolve 15 records (2 still unresolvable)."). Nothing is built: `backfill-vote-person-resolution.py` and ddp-sync's trigger already exist (SYNC-74).

## What the tool does and does not do (read from `origin/main` of ddp-open-states and ddp-sync, 2026-12-03)
* Selects `opencivicdata_personvote` rows with `voter_id IS NULL` and a non-empty `note`, **only for the US jurisdiction** (`ocd-jurisdiction/country:us/government`); resolves each by `PersonIdentifier` with scheme `bioguide` or `lis` (a unique match, or the one person with a current role); **never touches a row that already has a voter_id; no name matching.**
* The write (commit mode): `UPDATE opencivicdata_personvote SET voter_id = <person> WHERE id = <row>` for each resolved row, then **one more UPDATE: `opencivicdata_bill.updated_at = clock_timestamp()` for the bills of the filled roll calls** (OPEN-777, so the broker's after-scrape fetch re-reads them), all in one transaction. Nothing else.
* ddp-sync: `POST /ddp-sync/v1/trigger/vote-person-backfill?mode=dry-run` (default) or `?mode=commit` launches it as a Fargate task (family `ddp-scrapers-db`, the live-resolved RDS URL); it answers 202 with a `run_id`; the result is in the task log (CloudWatch `/aws/ecs/ddp-scrapers`). The trigger is the only supported way (PRIMITIVES: do not assemble `run-task` by hand).

## Part 0. Read-only baseline on production (now; paste the lines and keep the id list)
0a. The unresolved US rows the tool would see, and the Waltz subset:
```sql
SELECT count(*) AS unresolved_with_note
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE pv.voter_id IS NULL AND pv.note IS NOT NULL AND pv.note != ''
  AND ls.jurisdiction_id = 'ocd-jurisdiction/country:us/government';
```
Expected from the Mac replica (12-02): **17**, of which 15 Waltz (`note = 'W000823'`) and 2 Tedford (`note = 'T000493'`; the alert now says 6 Tedford votes: the replica lags; see "Not in this request").
0b. **The undo record: the exact ids of the rows that will change** (save this list on the host, like the relabel lists, and paste its md5 and line count):
```sql
SELECT pv.id
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE pv.voter_id IS NULL AND pv.note = 'W000823'
  AND ls.jurisdiction_id = 'ocd-jurisdiction/country:us/government'
ORDER BY pv.id;
```
Expected: **15 ids**, vote events dated 2025-01-03 to 2025-01-16. Also paste `SELECT count(*), min(ve.start_date), max(ve.start_date)` for the same rows.
0c. That Michael Waltz resolves to exactly one person: `SELECT p.id, p.name, p.current_role IS NOT NULL AS has_current_role FROM opencivicdata_personidentifier pi JOIN opencivicdata_person p ON p.id = pi.person_id WHERE pi.scheme = 'bioguide' AND pi.identifier = 'W000823';` Expected: one row, `ocd-person/f335088b-3b7b-5009-9dd9-f389ffe59cdb` (Michael Waltz). **If two persons share the identifier, or the id differs, stop and report.**
0d. Any other unresolved US row the tool would fill besides `W000823` (the list from 0a minus Waltz and Tedford): paste it; if there is any, say so before Part 1 (the tool fills every blank row it can, not only Waltz).

## Part 1. The dry run (only under a go note naming this file)
**Gates:** not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) and not Sunday from 02:00 UTC; no US scrape or US archive running; no other ddp-sync job in the last 10 minutes; record "now" (UTC).
Command: `POST /ddp-sync/v1/trigger/vote-person-backfill?mode=dry-run` (one call, no retry). Read the task log for: `Found N unresolved vote records with a usable note/identifier.` and `Dry run complete. Would resolve M records (K still unresolvable).`
**Expected: `Found` about 17 and `Would resolve 15 records (2 still unresolvable)`** (production may be a little different from the replica: say the numbers). **Stop and report, do not go to Part 2, if:** `Would resolve` is not 15; or it would resolve any row not in the 0b list; or the run errors. The dry run writes nothing.

## Part 2. The commit (a SECOND go note naming this file and "15 records")
**Gates:** Part 1's numbers matched; the 0b id list is saved; same timing gates; a **rollback point recorded** (RDS latest restorable time if you can read it; if not, "now" UTC as the marker).
Command: `POST /ddp-sync/v1/trigger/vote-person-backfill?mode=commit` (one call, no retry). Expected log line: `Done. Resolved 15 records (2 still unresolvable); B bills marked updated.` (B is the number of distinct bills of those roll calls, at most 15).
**Stop conditions:** `Resolved` is not 15; any error (the transaction rolls back as a whole: say so and do not retry).

## Part 3. Verification (read-only; paste the lines)
3a. `SELECT count(*) FROM opencivicdata_personvote WHERE id IN (<the 15 ids>) AND voter_id = 'ocd-person/f335088b-3b7b-5009-9dd9-f389ffe59cdb';` Expected **15**.
3b. The 0a count again: expected **2** (Waltz gone; Tedford's rows remain, see below). No row outside the 15 ids changed: `SELECT count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/government' AND pv.voter_id IS NULL AND pv.note IS NOT NULL AND pv.note != ''` equals the 0a number minus 15.
3c. The bills of those roll calls have a fresh `updated_at` (`SELECT min(updated_at), max(updated_at) FROM opencivicdata_bill WHERE id IN (SELECT bill_id FROM opencivicdata_voteevent WHERE id IN (SELECT vote_event_id FROM opencivicdata_personvote WHERE id IN (<the 15 ids>)))`): about the commit time.
Mac side (mine, after your note): the replica copy, and the next unmatched-voter alert should no longer list "Waltz".

## Rollback (not part of this request; a separate go and Ramon's call)
The change is 15 `voter_id` values set where they were NULL. To undo: `UPDATE opencivicdata_personvote SET voter_id = NULL WHERE id = ANY(<the saved 0b ids>) AND voter_id = 'ocd-person/f335088b-3b7b-5009-9dd9-f389ffe59cdb';`, and the bills' `updated_at` bump is harmless and not undone. A real undo would be a new request with its own go; the RDS restore point is the other route.

## Not authorized
Any other script or tool; `mode=commit` before a second go; any other state; any change to people files or the manifest; a load, scrape, archive or restart; resolving "Tedford" or any other name.

## Not in this request
"Tedford" (6 votes in the alert): his person file has only an Oklahoma state role until OPEN-1213 (people PR #64, draft) is merged and loaded, so the tool cannot resolve him; that needs a separate people load request later.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
