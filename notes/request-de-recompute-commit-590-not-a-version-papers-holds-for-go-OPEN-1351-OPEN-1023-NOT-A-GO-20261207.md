# Request (NOT A GO; holds until Ramon's own go in your session names Delaware and the count 590): Delaware `recompute-diff-order de` commit, 590 documents marked not-a-version (OPEN-1351, OPEN-1023)

Written by the State Specific Handling session, 2026-12-07. No hostnames or secrets here. Nothing in this note is a go. This is the commit step that your read-only note `449c3ad` (dry run) and request `46d5fdc` item 2 stopped short of; it does not repeat them.

## What I need from you
1. **Nothing today.** Hold this note. When Ramon gives his own go in your session that names Delaware and the count 590, run Parts 1 to 3 below, then stop and wait for my `reply-verified-de-recompute-590-...` note. If you want Ramon's go, ask him at his next /go with this note's id.

## What it does and why
Delaware's 295 floor amendment papers ("HA 1 to HB 114", "SA 2 to SS 1 for SB 5"), each stored as an html and a pdf document (590 rows), are not bill versions. Core PR #249 (`f78dc29c`, OPEN-1351) marks them. Until a commit does, 295 of 1,594 versions have no stage (18.5%, limit 5.5%) and Delaware's Stage 3 version-stage gate fails. Your dry run on production (13:49 UTC) read `1299 bills checked | unchanged=3166 corrected=0 nulled=0`, `is_bill_version: set=0 changed=590 not_a_version=590`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 0 documents: equal to my Mac numbers.

## Code
Core `fec877eb3a58e9e4613b16a250b675c395321d53` (scrapers image v150 = `ddp-scrapers:147`, per the PM; it holds `f78dc29c` as an ancestor, checked in git). The commit may also run from `f78dc29c` or later in a throwaway worktree on `PYTHONPATH`, as for the dry run. Print the commit. Prove the rule: `openstates/ddp_states/de.py` contains `PROCEDURAL_DOCUMENT_NOTE_PATTERN` (1 match). Older core: say so and stop.

## Part 1, gates (all read-only)
- Code as above; rollback point recorded (you cannot read the RDS latest restorable time; record "now" UTC).
- A backup of Delaware's `ddp_bill_version_document` rows (id, `is_bill_version`, `diff_from_previous_version`, `diff_baseline_id`) in a protected file.
- Nothing in flight for Delaware: no scrape, archive, people load or other recompute; no ddp-sync job for `de` in the last 10 to 12 minutes. Delaware has no ddp-sync timing entry yet (SYNC-231 `#353` is held), so it has no scheduled run; the Massachusetts and other states' windows are not Delaware's, but do not start inside Sunday 02:00 to 04:30 UTC.
- Baseline, read-only (production broker not involved; the open-states database):
```
select count(*), count(*) filter (where coalesce(d.diff_from_previous_version,'')<>''),
       count(*) filter (where d.is_bill_version is true), count(*) filter (where d.is_bill_version is false),
       count(*) filter (where d.is_bill_version is null)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:de/government';
```
My Mac replica reads `3166 | 0 | 3166 | 0 | 0` (replica `is_bill_version` already true everywhere). Report production's five numbers; a different baseline is a finding, not a reason to change anything.

## Part 2, the commit (holds until the go note)
A repeat dry run immediately before, reading exactly `de: [DRY RUN] 1299 bills checked | unchanged=3166 corrected=0 nulled=0` and `is_bill_version: set=0 changed=590 not_a_version=590`. **Stop rule:** `nulled` not 0, `corrected` not 0, `not_a_version` not 590, or any `diff_baseline_id` count above 0: post what you see and stop. Then `os-text-extract recompute-diff-order de --commit` (the list to a protected file), paste the summary lines exactly as printed.

## Part 3, after
Repeat dry run must read `unchanged=3166 corrected=0 nulled=0` and `is_bill_version: ... not_a_version=0` (nothing left to change). Counts after, same SQL: my expectation is `3166 | 0 | 2576 | 590 | 0`.

## Not authorized
Any `--commit` without Ramon's own go naming Delaware and 590; any other state or `all`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout, `replica_routing`, `legbot_replica`, `status: live`; session rows, scorecard rules or Voatz; an image build or release; any ddp-sync or api-v3 rebuild; the West Virginia steps (their own requests).

## What I check on the Mac side afterwards
Delaware's Stage 3 gates (the version-stage line must pass: expect 0 of 1,299 versions-with-no-stage after the flag, limit 5.5%), the not-a-version count 590 and flagged-with-comparison 0 on the replica once it catches up (RDS-side lag is not something I can check), other states unchanged, then the dev LegBot sample (line 12) and `validate_bill_stages`.

Tickets: OPEN-1351, OPEN-1023 (Delaware go-live).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
