# REQUEST (NOT A GO; Part 1 reads only, Parts 2 and 4 HOLD for Ramon's go): Vermont `remove-stale-documents vt`, then `recompute-diff-order vt`, on core `d8719e90`. OPEN-1068, OPEN-1491, OPEN-1493, epic OPEN-146. 2026-12-10, Onboard New States

**NOT A GO.** No go stated or quoted. **This note SUPERSEDES AND AMENDS** `request-vt-recompute-diff-order-after-rescrape-on-core-d8719e90-OPEN-1491-OPEN-1068-NOT-A-GO-20261210.md` (commit `dd8998c8`): do not run that request's Parts 1 and 2 as written; its recompute becomes Part 3 and Part 4 here, after the clean-up. Written by the Onboard New States session.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines.
2. **Part 1 (read-only dry run, no go needed once Part 0 holds):** `os-text-extract remove-stale-documents vt` WITHOUT `--commit`. Paste the exact lines. Stop if they differ from the expected ones.
3. **Part 2 (the clean-up commit; HOLDS for a go note from Ramon naming Vermont):** `remove-stale-documents vt --expect 4094 --list <file>`, once.
4. **Part 3 (read-only dry run of the recompute, after Part 2 is read back):** `recompute-diff-order vt --dry-run`. Paste the lines and the empty-after count. Stop if outside the ranges.
5. **Part 4 (the recompute commit; HOLDS for a go note naming Vermont and the count Part 3 printed).** Then stop until I post `reply-verified-vt-cleanup-and-recompute`.

## Why (plain words)
The Vermont rescrape (your report, ddp-sync `15747fb`) left every Vermont document twice: 8,188 rows for 4,094 papers (my read: `reply-verified-vt-rescrape-OPEN-1068-NOT-A-GO-20261210.md`). The documents key is (bill, version note, version date, source url), and OPEN-1493 cleaned the note, so the archive added a second row beside the old one (core's `remove-stale-documents` docstring, OPEN-564, says the old row stays when a note is renamed). api-v3 serves only the new rows, but the recompute and the search projection walk every row, so the recompute's numbers are distorted (Mac dry run: corrected=3661 and 382 not-a-version instead of about 966 and 191). The command `remove-stale-documents` removes the old rows safely; then the recompute reads true numbers.

## The code (full sha)
**Core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`**, from a throwaway worktree or copy on `PYTHONPATH` made as in the South Carolina re-extract route (note `493a4b74`): the production virtualenv's Python, outside the host's own core checkout (the live core is older). Prove it (paste the lines): the copy's commit equals the full sha; `openstates.__file__` points at the copy; `grep -c "Act Summary" openstates/ddp_states/vt.py` prints 1; `grep -n "Opens in a new window" openstates/utils/version_ordering.py` prints at least 1 line; `os-text-extract remove-stale-documents --help` runs from that copy.

## Gates (before Part 1, again before Part 2 and before Part 4)
* Nothing in flight for Vermont: no scrape, archive, load, recompute or ddp-sync job in the last 10 to 12 minutes (the clean-up must never run during a Vermont scrape or archive).
* Not Sunday 02:00 to 04:30 UTC, not inside the nightly windows (check ddp-sync's timing list) and not inside a weekly 12:00 slot's first hour.
* **Parts 2 and 4 only:** record "now" (UTC) as the restore point (the host cannot read the RDS latest restorable time); a repeat dry run just before reads the same numbers as the earlier one; keep the change list (mode 600).

## Part 0: baselines (read-only SQL; paste the rows; mine, measured on the Mac replica, are in the comments)
```sql
-- documents (Mac: 8188), distinct (bill, address) (Mac: 4094), notes with the suffix (Mac: 4094), versions (Mac: 4094)
select count(*) as documents,
       count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.version_note ilike '%Opens in a new window') as suffix_notes
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:vt/government';

select count(*) as versions from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:vt/government';

-- not-a-version flags (Mac: 191 false, sitting on the NEW rows), baselines set
select count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:vt/government';
```
If the SQL column names differ on the host's schema, use the same meaning and say so. **Stop (no Part 1) if documents is not 8,188, distinct (bill, address) is not 4,094, suffix notes is not 4,094 or versions is not 4,094.**

## Part 1: dry run of the clean-up (read-only)
`PYTHONPATH=<the copy> os-text-extract remove-stale-documents vt` (no `--commit`).
**Expected (Mac dry run, same core):**
```
vt: [DRY RUN] documents=8188 stale=4094 removed=4094 kept_last_copy=0 kept_no_file_hash=0
after: documents=4094 distinct (bill, address)=4094
```
**Stop and report (do not commit; do not guess why) if any number differs, the output names another state, or there is a traceback.** The command removes only rows whose note and date match no current version AND where a current row has the same address and sha256 hash; S3 files are untouched; it re-plans inside one transaction and aborts if anything changed; it clears the diff_baseline_id pointers to removed rows, so the recompute must follow.

## Part 2: the clean-up commit (HOLDS for a go note naming Vermont)
1. Gates, restore point, repeat dry run identical to Part 1.
2. One run, all-or-nothing, never retried with another number: `PYTHONPATH=<the copy> os-text-extract remove-stale-documents vt --expect 4094 --list <lasting path>/vt-remove-stale-<date>.csv`. Paste the committed line, the list's row count and md5, start and end times.
3. Read-back (the Part 0 SQL again): **documents 4,094; distinct (bill, address) 4,094; suffix notes 0; versions 4,094; not-a-version flags still 191** (they sit on the kept new rows). A repeat dry run reads `stale=0 removed=0`.
4. Risks (say so to Ramon): the old rows carry the old baselines and diffs (the recompute replaces them); between Part 2 and Part 4 some Vermont comparisons have no baseline; do not leave the gap open long, and run no archive in between.

## Part 3: recompute dry run (read-only, after Part 2 is read back)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order vt --dry-run --list <lasting path>/vt-recompute-dry1-<date>.csv`, and the empty-after snippet from `dd8998c8` (same snippet; it never commits).
**Expected (not yet measured on the cleaned data; from the pre-rescrape Mac measure, so treat as a range, not a promise):** `corrected` between 920 and 1,010; `nulled=0`; `is_bill_version set=0 changed=191` (not 382); `empty_after_among_corrected` at most 450. Record the other numbers (unchanged, baseline set/changed/cleared) and I read them.
**Stop and report (do not commit) if:** `nulled` is not 0; `is_bill_version` changed is not 191 (outside 185 to 195); `corrected` is outside 920 to 1,010; `empty_after` is above 450; any traceback; another state named.

## Part 4: the recompute commit (HOLDS for a go note naming Vermont and the count from Part 3)
**Status of the earlier go, said plainly:** Ramon's earlier pre-approval covered the recompute only after my `reply-verified-vt-rescrape`, which would have been after a clean rescrape verification. That verification found the doubled rows, so it is not clean. The clean-up (Part 2) is NEW and needs its own go from Ramon naming Vermont; **do not assume the old go covers it, and do not assume it covers Part 4's changed numbers.** The PM brings the go; I do not state one.
1. Gates, restore point, repeat dry run identical to Part 3.
2. One run: `PYTHONPATH=<the copy> os-text-extract recompute-diff-order vt --commit --list <lasting path>/vt-recompute-commit-<date>.csv`. Paste the lines, row count and md5.
3. Trial after: `corrected=0 nulled=0`, `is_bill_version changed=0`, `diff_baseline_id` set/changed/cleared 0.
4. Read-back: documents 4,094, flag false 191, errors 0, baselines set count recorded.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Vermont stale-document clean-up (dry run, then ONE commit if the dry run reads 4,094 removed), then the Vermont recompute as in the note"

## For Ramon's eye, NOT decisions (OPEN-1492 passage labels; ONS reading, not decided rules; nothing here is for you to act on)
* 2 "Proposed Constitutional Amendment agreed to" are labelled passage.
* 1 "3rd reading refused ... Failed" is labelled passage.
* 1 "Veto ... sustained" is labelled passage.
* Two of the 43 passage-labelled events carry result "fail" (the refused third reading and the sustained veto).

## Standing statement
This clean-up request stays **NOT A GO**. The recompute must **NOT** run before the clean-up is done and read back. The earlier recompute pre-approval does **not** cover the clean-up: it is its own go item for Ramon, naming Vermont.

## Not authorized
Any commit without a go naming Vermont; any other state or `all` (**Hawaii, Mississippi, Arizona and Michigan have the same leftover pattern but are NOT included here; they are separate and not part of this ask**); a scrape, re-import, refresh, re-extract, relabel, archive run or people load; S3 deletes; any restart, manifest change, rollout, core pin move, image build; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; `replica_routing`, `legbot_replica`, session rows, scorecard steps, LegBot, Voatz, `status`; any value or secret in a reply.

## Rollback
The restore point recorded in each commit part is the last resort and only if Ramon asks. The removed rows are re-creatable by re-archiving (S3 files are untouched; the old and new rows share identical text and hash). The change lists hold what changed.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Vermont documents 4,094 and distinct (bill, address) 4,094; 0 notes with the suffix; the 191 not-a-version flags intact; version and vote counts unchanged (4,094 / 151); the fingerprints (hash and text) of the kept rows unchanged; `quality_check.py --structural vt` (core exported from `d8719e90`); a trial of the recompute on the replica reading `corrected=0 nulled=0`; the Part 3 numbers re-measured against yours; other states' rows unchanged. Then `reply-verified-vt-cleanup-and-recompute` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's); the recompute figures after the clean-up (a range from the pre-rescrape measure); whether the unique-vote-keys check will run (skipped today); whether the five fix PRs are merged and live.

Tickets: OPEN-1068, OPEN-1491, OPEN-1493; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
