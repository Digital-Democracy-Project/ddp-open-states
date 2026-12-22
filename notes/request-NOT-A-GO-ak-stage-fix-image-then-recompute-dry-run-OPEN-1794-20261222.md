# REQUEST (NOT A GO: each step holds for Ramon's own words in your session): Alaska, four "(fld H)" / "(fld S)" copies get a stage: the dry run of `recompute-diff-order ak` on core 20c48db1, then (a separate go) the save. OPEN-1794. State Specific Handling, 2026-12-22

**Prod must not start on this note: each step needs Ramon's OWN words in your session, quoted in a go- note naming the step.**

## What I need from you
1. **Part 0 now, read only** (gates and baselines): tell me the numbers. Do not start Part 1.
2. **Only after a go note quoting Ramon's own words for exactly the dry run:** Part 1 (the dry run, writes nothing, once), then report the printed lines.
3. **Part 2 (the save) holds for a SEPARATE go** that names the numbers Part 1 printed. Do not ask for it until I have posted `reply-verified-ak-recompute-dry-run`.
4. **Part 3 (the data-service rebuild)** is a separate, later step with its own go (see "Order"): nothing in Parts 1 and 2 waits for it.

## Why, in plain words
Four Alaska bill versions have no stage (introduced, passed and so on), so "What changed" and the stage filters cannot place them: the "(fld H)" or "(fld S)" copies of HCR 7, HCR 12, SCR 3 and SCR 15. Each of those bills has exactly two versions, the bare one and the copy (same text, the chamber's note in the header). Core #366 (merged, `d5bd4c6b`) reads a bare name whose only note is `(fld H)` or `(fld S)` as **introduced** (Alaska only; no other state, no other Alaska name changes: across all 1,529 stored Alaska names exactly these four differ). The stage is worked out from the name when it is read, not stored, so it needs no data write. What IS stored is each document's place in its bill's comparison lineage (`diff_baseline_id`, `diff_from_previous_version`): the four copies have none, because the text-extract code skipped versions of unknown stage. `recompute-diff-order ak` gives them their place. Tickets: OPEN-1794 (Ramon, /ask-me 2026-12-21: read these as introduced), OPEN-978.

## The code (full shas)
* **Image `v234`** = `ddp-scrapers:231` / `ddp-scrapers-db:158` / `ddp-scrapers-ca:121` (built and registered by the PM, your 12-22 update): **core `20c48db1477745617118789f18d29837312bf17d`** (carries #366 `d5bd4c6b`), scrapers `9f87bc78156dd8db339bd122beada79887d83f04`, ddp-open-states main `2ab7622e`.
* **The recompute runs on the host, not in a task** (you cannot launch ECS from there and need not): from a **throwaway export of core `20c48db1477745617118789f18d29837312bf17d` on `PYTHONPATH`** (Route B, no restart), the way your earlier Connecticut, New Hampshire and Mississippi recomputes ran: `git archive 20c48db1477745617118789f18d29837312bf17d openstates` into an EMPTY folder (or a worktree at that sha), removed afterwards. **Prove the rule is present and paste the lines:** `python -c "import openstates; print(openstates.__file__)"` points into that folder; `grep -c "fld" openstates/ddp_states/ak.py` is not 0 and the file holds `version_note_stage`; and, the decisive one, `python - <<'EOF'` with `from openstates.utils.version_ordering import version_stage; print([version_stage("Alaska", n) for n in ("HCR 7(fld H)", "HCR 12(fld H)", "SCR 3(fld H)", "SCR 15(fld S)", "CCS HB 381(fld H)")])` prints **`['introduced', 'introduced', 'introduced', 'introduced', <conference stage>]`**, NOT `None` for the first four (a core before #366 prints `None`: then stop, you have the wrong core). *I read the function names and the test from the PR; the exact printed form of the stage constant is my reading, say if it prints differently.*

## Order: does the api-v3 / ddp-sync rebuild have to come first? NO.
* **The dry run and the save need ONLY the core on `PYTHONPATH`** (the stored-rule core), not a rebuilt api-v3 or a rebuilt ddp-sync (the same finding as `update-core-pin-...-recompute-needs-only-the-pin`: `recompute-diff-order` takes the state's rules from the core it imports and reads no per-state label).
* **What does need the rebuild** is only the **reading**: the website's "What changed" and the stage filters (and the broker's stage gate) are computed from the name by the core inside the **two api-v3 copies** (and ddp-sync's loader for new data). Until those are rebuilt on core `20c48db1` the four copies still read "no stage" on the site, even after the recompute. So the order I recommend is: Part 1 (dry run) -> Part 2 (save, separate go) -> Part 3 (rebuild both api-v3 copies, then EC2 ddp-sync, RUNBOOK "api-v3 release": `DDP_CORE_SHA=20c48db1477745617118789f18d29837312bf17d`, the check `check-core-pin-drift.py --image-core 20c48db1477745617118789f18d29837312bf17d`, and ddp-sync's `DDP_CORE_SHA` / `DDP_SCRAPERS_SHA` per SYNC-180/188). **Part 3 is one release step shared by OPEN-1791, 1792, 1794 and 1795, with its own go and its own request; it is not asked here.** The PM's note says the v234 core-pin drift check FAILS until that rebuild is done: that is expected and does not block Parts 1 and 2.

## Part 0: gates and baselines (read only)
**Gates (before Part 1, and again before Part 2):** the code lines above pasted; **no Alaska scrape, load, archive, recompute or other ddp-sync job in flight and none in the last 10 to 12 minutes**; away from **05:00 to 07:00 UTC** and from Alaska's own scheduled scrape/archive start (read `openstates_scrape.timing` for ak; I do not know it); nothing else running a recompute. **Part 2 only:** record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time), a repeat dry run just before it printing the same numbers, and the backup below taken and verified.

**Baselines (counts only; mine are the Mac replica of 12-22 about 05:10 UTC, so say if production differs, do not guess why):**
```sql
-- Alaska documents: total, is_bill_version true, with a comparison, with a baseline, errors.   Mine: 1,529 | 1,529 | 675 | 675 | 0
select count(*), count(*) filter (where d.is_bill_version), count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.diff_baseline_id is not null), count(*) filter (where d.is_error)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ak/government';
-- The four copies and their bare siblings.  Mine: 8 rows; every one is_bill_version true, baseline NULL, comparison NULL
select b.identifier, d.version_note, d.is_bill_version, d.diff_baseline_id, d.diff_from_previous_version is not null
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ak/government' and b.identifier in ('HCR 7','HCR 12','SCR 3','SCR 15') order by 1,2;
-- Whole table.  Mine: 537,720
select count(*) from ddp_bill_version_document;
```
Alaska bills 850, stored versions 1,529 (Mac). Keep, for Part 3's read-back, the count and md5 of (document id, `diff_baseline_id`, md5 of `diff_from_previous_version`) for Alaska and the same fingerprint of every OTHER state's rows.

## Part 1: the dry run (needs Ramon's own words; writes nothing)
`os-text-extract recompute-diff-order ak --dry-run --list <new file, mode 600>` from the throwaway core. Paste every printed line (the `ak: [DRY RUN] N bills checked | unchanged=... corrected=... nulled=...` line and the `diff_baseline_id` / `is_bill_version` lines) and the list's row count.
**Expected (my reading, NOT measured: I could not run the tool against production data):** the change list holds **only documents of the four bills HCR 7, HCR 12, SCR 3, SCR 15**, at most **4 rows (one per copy)**, `nulled=0`, `is_bill_version` changed 0, no error. The copies are the only Alaska documents whose lineage position can change: the Mac numbers above show the 4 copies with no baseline and no comparison today. Because the copy differs from its bare sibling by 7 characters in the header, I expect each copy to gain a baseline pointing at its bare sibling and a very small comparison. **Stop (no save, report) on:** any traceback or error line; a changed row for any bill other than those four; `nulled` above 0; more than 4 changed rows; the proof lines (core) not as above.

## Part 2: the save (HOLDS for a SEPARATE go naming the numbers Part 1 printed)
1. Mode-600 backup file on the host (not in a note): for ALL Alaska documents (expected 1,529 rows) the document id, `diff_baseline_id`, `diff_from_previous_version`, `is_bill_version`, `updated_at`. Report its row count and md5.
2. A fresh dry run: the same numbers as Part 1.
3. `os-text-extract recompute-diff-order ak --commit --list <NEW file>` **once** (an existing list is never overwritten; `--expect` is only for the baseline-only / word-view forms, so none here). The commit saves bill by bill (the dev's 12-12 correction): a rerun needs its own go.
4. A repeat dry run: **all zeros** (`corrected=0 nulled=0`, nothing in the list).
5. The Part 0 fingerprints again: the Alaska fingerprint changes on at most those 4 rows; **every other state's fingerprint and the whole-table total (537,720) stay equal.**
**Stop** on any difference, any traceback, any bill outside the four.

## Rollback (a SEPARATE go)
The mode-600 backup is the way back (restore the four rows' `diff_baseline_id` and `diff_from_previous_version` to the backup values, in one transaction, after Ramon's own words). The normal recompute has no `--undo` (that belongs to the word view). The restore point is recorded before Part 2 as the coarser fallback. No retry the same night after a failure.

## What I check on the Mac afterwards (read only; once the replica catches up)
The Part 0 queries: the four copies hold a baseline (their bare sibling) and a comparison; Alaska 1,529 documents unchanged, `is_bill_version` true 1,529, comparisons 675 -> 675 + at most 4, errors 0; other states' fingerprints equal. After Part 3 (the rebuild): the stage of the four names through the data service reads introduced (the no-stage count 4 -> 0 of 1,529); `quality_check.py --structural ak`.

## Not authorized by this note
Part 1 or Part 2 without its own go note quoting Ramon; any other state; `--baseline-only`, `--flags-only`, `--wordwise`; any scrape, archive, load or image launch; any rebuild of api-v3 or ddp-sync (Part 3 is a separate request and go); the undo; any other core sha. Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
