# OPEN-1419: what openstates-core's import does when a vote event is re-emitted (measured 2026-12-08)

Ticket OPEN-1419 (blocks OPEN-1027). Plan question: ddp-infra `PLAN-illinois-legiscan-named-votes.md`, sections 7 and 11 ("open unknown").

## Result in plain words

**REPLACE and CLEAR. Not merge.** When the same vote event is imported again, core updates the same stored event row and makes its voter list exactly what the new emission says:

* **Run B** (re-emitted with 2 different voters): the 3 old voters are gone; only the 2 new ones remain. Nothing from run A is kept.
* **Run C** (re-emitted with no voters, counts only): all voter rows are deleted; the event row and its counts stay.
* **No second event row** in any run (one row throughout, same id). **No duplicate voter rows** (total PersonVote rows in the database: 3, 2, 0, 3).
* **A voter that does not resolve to a person** is stored, not dropped: the row keeps `voter_name` as emitted and `voter_id` is NULL. (Run B: "Nomatch Zed".)
* A re-fill after a clear works: run A2 (run A's list again after C) gives the 3 voters back on the same row.

So the plan's required "newest dataset wins" behaviour holds for core's import; the design does not return to Ramon on this point. No core code was changed.

## What was measured, and how

* **Core:** `Digital-Democracy-Project/openstates-core` `ddp/main` at commit `4272802bbb05882630996681e6f879f8378631ea` (2026-12-08, merge of PR #258), exported with `git archive ddp/main openstates` into a scratch folder and put first on `PYTHONPATH` (the dev checkout's own core is far behind). Python from the dev checkout's venv; `openstates.__file__` confirmed to be the scratch export.
* **Database:** a throwaway `postgres:16-alpine` container on 127.0.0.1:55419 with its own name, built with core's own `os-initdb` (no PostGIS needed). Not the shared replica, not `openstates_dev`, not production. **Dropped afterwards** (container stopped and removed with its anonymous volume; `docker ps -a` shows nothing of it, and none of the 12 dangling volumes is from today).
* **Import path:** core's own `openstates.cli.update.do_import` (the function `os-update` and the cloud load use), which runs `JurisdictionImporter`, `BillImporter`, `VoteEventImporter` and `EventImporter` over a directory of JSON files. The JSON was written by core's own scrape classes (`Bill`, `VoteEvent`, `as_dict` with `JSONEncoderPlus`) in the scrape-output format, one directory per run. Each run re-emits the same jurisdiction, bill and vote event.
* **Synthetic data only:** jurisdiction `ZZ` ("Synthetic Zed"), session 2026, bill `HB 1`, one vote event "Passage of HB 1" dated 2026-03-01, counts yes 2, no 1 (identical in every run), five synthetic members (Alpha, Bravo, Charlie, Delta, Echo Synthetic) seated in the lower chamber.
* **Event identity used in the test:** no `identifier` and no `dedupe_key` on the emitted event, so core matches it on session + bill + motion text + start date + organization (`VoteEventImporter.get_object`). That is the realistic case for a reader that emits bare events; an event emitted with an identifier or dedupe key is matched on that instead.

## The three row listings (plus the re-fill)

| Run | Emitted voters | Import report (vote_event) | Event rows | Stored voter rows afterwards |
|---|---|---|---|---|
| A | Alpha yes, Bravo yes, Charlie no | 1 insert | 1 | Alpha yes, Bravo yes, Charlie no (all resolved to a person) |
| B | Delta yes, "Nomatch Zed" no | 1 update | 1 (same id) | Delta yes (resolved), "Nomatch Zed" no (voter_id NULL). Alpha, Bravo, Charlie gone |
| C | none | 1 update | 1 (same id) | none (0 rows); counts yes 2, no 1 still there |
| A2 | as run A | 1 update | 1 (same id) | Alpha yes, Bravo yes, Charlie no |

Full raw output of the runs (event id shortened to its last 12 characters, `71d665299a56`, the same in all four):

```
=== run A: voters emitted=[('yes', 'Alpha Synthetic'), ('yes', 'Bravo Synthetic'), ('no', 'Charlie Synthetic')]
import report: {'jurisdiction': {'insert': 0, 'update': 0, 'noop': 1}, 'bill': {'insert': 1, 'update': 0, 'noop': 0}, 'vote_event': {'insert': 1, 'update': 0, 'noop': 0}, 'event': {'insert': 0, 'update': 0, 'noop': 0}}
--- stored after A ---
vote_event rows: 1
  event id=71d665299a56 bill=HB 1 motion='Passage of HB 1' start=2026-03-01 identifier='' dedupe_key=None result=pass
  counts: [('no', 1), ('yes', 2)]
  person_vote rows: 3
    option=no   voter_name='Charlie Synthetic'    voter_id=Charlie Synthetic
    option=yes  voter_name='Alpha Synthetic'      voter_id=Alpha Synthetic
    option=yes  voter_name='Bravo Synthetic'      voter_id=Bravo Synthetic
  total PersonVote rows in db: 3 | VoteCount rows: 2
=== run B: voters emitted=[('yes', 'Delta Synthetic'), ('no', 'Nomatch Zed')]
import report: {'jurisdiction': {'insert': 0, 'update': 0, 'noop': 1}, 'bill': {'insert': 0, 'update': 0, 'noop': 1}, 'vote_event': {'insert': 0, 'update': 1, 'noop': 0}, 'event': {'insert': 0, 'update': 0, 'noop': 0}}
--- stored after B ---
vote_event rows: 1
  event id=71d665299a56 bill=HB 1 motion='Passage of HB 1' start=2026-03-01 identifier='' dedupe_key=None result=pass
  counts: [('no', 1), ('yes', 2)]
  person_vote rows: 2
    option=no   voter_name='Nomatch Zed'          voter_id=NULL (unresolved)
    option=yes  voter_name='Delta Synthetic'      voter_id=Delta Synthetic
  total PersonVote rows in db: 2 | VoteCount rows: 2
=== run C: voters emitted=[]
import report: {'jurisdiction': {'insert': 0, 'update': 0, 'noop': 1}, 'bill': {'insert': 0, 'update': 0, 'noop': 1}, 'vote_event': {'insert': 0, 'update': 1, 'noop': 0}, 'event': {'insert': 0, 'update': 0, 'noop': 0}}
--- stored after C ---
vote_event rows: 1
  event id=71d665299a56 bill=HB 1 motion='Passage of HB 1' start=2026-03-01 identifier='' dedupe_key=None result=pass
  counts: [('no', 1), ('yes', 2)]
  person_vote rows: 0
  total PersonVote rows in db: 0 | VoteCount rows: 2
=== run A2: voters emitted=[('yes', 'Alpha Synthetic'), ('yes', 'Bravo Synthetic'), ('no', 'Charlie Synthetic')]
import report: {'jurisdiction': {'insert': 0, 'update': 0, 'noop': 1}, 'bill': {'insert': 0, 'update': 0, 'noop': 1}, 'vote_event': {'insert': 0, 'update': 1, 'noop': 0}, 'event': {'insert': 0, 'update': 0, 'noop': 0}}
--- stored after A2 ---
vote_event rows: 1
  event id=71d665299a56 bill=HB 1 motion='Passage of HB 1' start=2026-03-01 identifier='' dedupe_key=None result=pass
  counts: [('no', 1), ('yes', 2)]
  person_vote rows: 3
    option=no   voter_name='Charlie Synthetic'    voter_id=Charlie Synthetic
    option=yes  voter_name='Alpha Synthetic'      voter_id=Alpha Synthetic
    option=yes  voter_name='Bravo Synthetic'      voter_id=Bravo Synthetic
  total PersonVote rows in db: 3 | VoteCount rows: 2
```

## Why (read in core, matches the measurement)

`BaseImporter.import_item` finds the existing event, and `_update_related` compares the new `votes` list with the stored one: a non-empty new list that differs deletes the stored rows and writes the new ones; an empty new list with stored rows deletes them (`elif not items and dbitems_count: do_delete = True`). `votes` is not in `merge_related` (only the jurisdiction importer lists a merge key), so no merging happens for vote events. Counts and sources use the same rule. Read from code, not measured: `VoteEventImporter.postimport` deletes a bill's stored vote events that were **not** emitted in the import that saw that bill, so an event whose identity changes (different motion text or date) is deleted and a new one is created, rather than keeping the old voters.

## What this does not cover

* The Illinois reader itself (not built yet): if it emits an event with a changing identifier, or a changed motion text or date between weeks, it falls under the postimport rule above (old event removed, new one created), not under replace/clear; the result is the same for the stored voters.
* A partial import: an event for a bill that is **not** emitted in a run is deleted only if that bill's other events were emitted (the delete list is per seen bill). A bill missing from a run is untouched. Not measured here.
* Only the import was measured, not the downstream sync to the broker.

## Harness

The script that produced the runs is not committed (synthetic, a page long); the method above reproduces it: create division, jurisdiction, three organizations and five persons with memberships through core's models, then for each run write the JSON files and call `update.do_import(ZZ(), Namespace(module=<run>, allow_duplicates=False))`.
