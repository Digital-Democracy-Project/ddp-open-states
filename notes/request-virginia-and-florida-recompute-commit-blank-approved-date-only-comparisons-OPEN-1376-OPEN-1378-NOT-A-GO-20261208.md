# REQUEST (NOT A GO; every write waits for Ramon's own go naming the state): Virginia and Florida `recompute-diff-order` commits, dry run first (OPEN-1376, OPEN-1378, OPEN-1078, OPEN-1076; Votebot Upgrades; Ramon: no go given by this note)

Nothing below runs until a `go-` note names this file **and the state**. Part 0 and the dry runs are read-only and can be done now. Virginia and Florida are **separate gos**.

## What I need from you
1. **Now, read-only:** Part 0 (core commit, baselines, nothing in flight). Paste the lines.
2. **Dry run again for each state, read-only** (counts can move; the Florida 4-bill rescrape of 15:13 UTC ran after your first dry run). Paste the exact lines.
3. **Only under Ramon's own go naming Virginia:** `recompute-diff-order va --commit`, once. **Only under his own go naming Florida:** `recompute-diff-order fl --commit`, once. Report each step's exact lines and stop for my `reply-verified`.

## Why (plain words)
**Virginia:** 3,630 stored text comparisons only say "Approved <date>" (a signature line). Ramon, 2026-12-08, via the PM pop-up: **"Yes, blank them (Recommended)"**; earlier 12-07: "Yes, show no change". Core `clean_va_text` (openstates-core #256) makes those comparisons empty, and fixes the other noise (10,306 comparisons change in all). **Florida:** the `clean_fl_text` cleaner (core #255; manifest line live since 12-08 04:13 UTC, your `bf84cdc`) changes 8,248 comparisons, 489 of which become empty (PDF whitespace re-spacing, a dropped "A bill to be entitled" line). Stored data changes only by this recompute.

## Code
Core **`1db97f92`** (the rule is in the running api-v3, ddp-sync and the scrapers image; your trial `aa8ad8e` ran it). Same method as your trial: a throwaway worktree on `PYTHONPATH`, and **prove the rule is present** (`_clean_fl_text` in `ddp_states/fl.py`; the Virginia cleaner in `ddp_states/va.py`) in the run's output or by `grep`.

## Part 0 (read-only, paste the lines)
0a. The core commit you run and the grep proving each rule. 0b. The restore marker: RDS latest restorable time if you can read it, else "now" UTC. 0c. Locks: no `fl` or `va` job running (empty cluster is enough), no ddp-sync job in the last 10 to 12 minutes, **not Sunday from 02:00 UTC, not within 20 minutes of a nightly start** (read ddp-sync's `openstates_scrape.timing`). 0d. Baselines per state (Mac replica 2026-12-08, equal to your trial): documents, flagged and with-comparison counts:
```sql
SELECT count(*) FILTER (WHERE d.is_bill_version) AS versions, count(*) AS docs
FROM opencivicdata_billdocument d
JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:<fl|va>/government';
```
(run it for `fl` and for `va`; if a column name differs on your side, say so and use the equivalent). Also the output of the dry run saved with `--list <file>` (its CSV is the per-document record).

## Dry runs (read-only; paste)
`recompute-diff-order fl --dry-run --list <file>` and `... va ...`. **Expected (your 12-08 trial, equal on the Mac):** `fl: 7702 bills checked | unchanged=11824 corrected=8248 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`; `va: 4430 bills checked | unchanged=15376 corrected=10306 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=1865`, `diff_baseline_id: set=0 changed=0 cleared=0`. **Stop and report** if a state differs by more than a few (new bills since), `nulled` is not 0, `diff_baseline_id` changes, or any other state is touched.

## Commits (hold until a go note naming the state)
**Gates:** the go names the state and core `1db97f92`; 0b to 0d pasted within the hour; the dry run just before still equals the expected lines. One state per go, once, no retry. **After the commit (you):** the commit's own summary lines, then repeat 0d's counts; **expected: the same document counts, no change to is_bill_version or baselines.** **Rollback:** there is no row-level undo (the stored comparison text is replaced); the restore marker from 0b is the only rollback, and a second recompute with the old cleaner is not offered. Because of that, please do the Virginia and Florida commits as **two separate runs**, Virginia first only if Ramon names it first.

## What I check on the Mac side afterwards (then a `reply-verified` note)
Per state: documents and flagged counts equal to your lines; **empty comparisons = 3,630 for Virginia and 489 for Florida** (my own count from the same dry run); no flagged paper with a stored comparison; other states and whole-table totals unchanged; `quality_check.py --structural` for the state still green.

## Not authorized (do not do)
Any `--commit` before its go note; any other state or `all`; a scrape or rescrape; a restart, rebuild, release or manifest change; `archive.enabled`, `status`, `replica_routing`, `legbot_replica`; LegBot runs; the Florida people load (separate request, same date).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
