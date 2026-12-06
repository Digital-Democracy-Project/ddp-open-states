# REQUEST (not a go): South Dakota, recompute the 314 stored Enrolled comparisons on the core commit that carries OPEN-1321

Written 2026-12-06 (UTC) by the Website Upgrades session. **Nothing here is a go.** The fix is merged: openstates-core #244 is on core `main` as merge commit `7b94ea56a671617a5da948331a80d3647da0adf9` (PR head `ea554bfb`, Review Tickets reviewed it good). **Part A is read-only and needs no go; Part B writes and starts only on a go note that quotes Ramon's own words naming South Dakota.** No hostnames, no secrets, nothing outside South Dakota. It pairs with request `be88553` (South Dakota's one re-read; correction `71a3b71`: scrapes run in parallel).

## What I need from you
1. **Part A1, read-only, no go needed.** In a throwaway worktree of the openstates-core fork at `7b94ea56a671617a5da948331a80d3647da0adf9`, prove the rule is present: `7b94ea56a671617a5da948331a80d3647da0adf9` contains `openstates/ddp_states/sd.py` with `def clean_text` and `_clean_sd_enrolled`, and `git merge-base --is-ancestor 96bfa962 7b94ea56a671617a5da948331a80d3647da0adf9` exits 0 (or `7b94ea56a671617a5da948331a80d3647da0adf9` is that head). Say which scrapers image / core commit is in the active `ddp-scrapers` revision and whether it already contains `7b94ea56a671617a5da948331a80d3647da0adf9` ; also (read-only, once the image is built) say whether the image named by the PM's note has core at or after that commit and scrapers at or after `6bc6c8c5` (`git merge-base --is-ancestor` for each).
2. **Part A2, read-only baselines.** Run B1 and B2 below on the production database and paste the numbers. They must equal the expected-before line (the Mac replica read on 2026-12-05); if they differ, report and stop.
3. **Part A3, dry run (no go needed, writes nothing).** With the worktree at `7b94ea56a671617a5da948331a80d3647da0adf9` on `PYTHONPATH`: `os-text-extract recompute-diff-order sd --session 2026 --list <FILE-IN-A-NEW-EMPTY-DIR> --dry-run` (the default is a dry run; do not pass `--commit`). Paste every summary line exactly and the number of rows in the list. Then **stop and wait.**
4. **Part B, the commit. HOLDS for a go note naming South Dakota.** The same command with `--commit` and the same `--session 2026`, once, no retry. Then report the three summary lines and run B1 and B2 again.

## The image that must carry the fixes (one South Dakota re-read)
The South Dakota re-read of `be88553` should run on ONE scrapers image whose **core is at or after `7b94ea56a671617a5da948331a80d3647da0adf9`** (OPEN-1321, the Enrolled cleaner) and whose **scrapers is at or after `6bc6c8c5`**, which carries every merged scrapers PR the PM is batching: #445 `6c0ea9aa` (South Dakota refusals, OPEN-1318), #446 `f148ab2b`, #447 `29a7ef4c`, #448 `b6e21d00`, #449 `af2f5e90`, #450 `6bc6c8c5` (merge-order commits from the scrapers fork). The PM names the image tag and `ddp-scrapers` task-definition revision in a note when it is built; **read them from that note, not from this one.** Part A item 2 proves the image carries both. If the image is built without the core commit nothing breaks (the 314 stored Enrolled comparisons change only by Part B, which does not need an image); the next image carries it.

## Why
South Dakota's Enrolled comparisons are about 54 percent noise: of the 63,166 changed lines in the 314 Enrolled comparisons, 18,585 are blank lines and several thousand are the cover heading and the Governor's certification block, so LegBot's Enrolled change summary would describe a signature page (OPEN-1321, found by OPEN-987). openstates-core #244 cleans the two texts of a comparison, on copies, when the newer text is an enrolled print; the stored text is never changed. A comparison is only rewritten by `recompute-diff-order`; the archiver skips documents it already has, so **no scrape or image is needed for the 314 stored comparisons**.

Ramon decided on 2026-12-05 "Build the cleaner first" (OPEN-987). Ramon's go for the commit is separate and not given yet.

## The exact code
Openstates-core fork `Digital-Democracy-Project/openstates-core`, commit `7b94ea56a671617a5da948331a80d3647da0adf9` (the merge of #244; the PR head is `ea554bfb`). The prod agent cannot launch the scrapers image (ECS is denied to its host): run the command from a throwaway worktree of the fork at `7b94ea56a671617a5da948331a80d3647da0adf9` on `PYTHONPATH`, as for earlier recomputes, and **prove the rule is present first (Part 0)**. Remove the worktree afterwards. Do not touch the production checkout's own core.

**Image note (so there is ONE South Dakota re-read):** for the scheduled or requested South Dakota scrape (`sd-reread-request`, scrapers `6c0ea9aa`, #445), the scrapers image should be built from a core that already contains `7b94ea56a671617a5da948331a80d3647da0adf9`, so that the archiver cleans any new Enrolled comparison the same way. If that image is already built without it, nothing breaks: no new South Dakota Enrolled document appears in a re-read of the 2026 session (all 314 are stored), and the next image carries it; this recompute does not depend on the image either way.

## Baselines: exact read-only SQL (Part A2 and again after Part B)
```sql
-- B1 South Dakota session 2026: documents and stored comparisons
with sd as (select d.* from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
            join opencivicdata_legislativesession s on s.id=b.legislative_session_id
            where s.jurisdiction_id like '%/state:sd/%' and s.identifier='2026')
select count(*) documents,
       count(*) filter (where version_note='Enrolled') enrolled_documents,
       count(*) filter (where version_note='Enrolled' and diff_from_previous_version<>'') enrolled_nonempty_comparisons,
       coalesce(sum(length(diff_from_previous_version)) filter (where version_note='Enrolled'),0) enrolled_comparison_chars,
       count(*) filter (where version_note<>'Enrolled' and diff_from_previous_version<>'') other_nonempty_comparisons,
       md5(string_agg(d_id||':'||coalesce(diff_from_previous_version,'<null>'), ',' order by d_id) filter (where version_note<>'Enrolled')) other_comparisons_md5
from (select sd.*, sd.id::text d_id from sd) x;

-- B2 changed lines (plus or minus lines, not the two header lines) in the Enrolled comparisons, and how many are blank
with sd as (select d.* from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
            join opencivicdata_legislativesession s on s.id=b.legislative_session_id
            where s.jurisdiction_id like '%/state:sd/%' and s.identifier='2026' and d.version_note='Enrolled'),
     l as (select regexp_split_to_table(diff_from_previous_version, E'\n') line from sd)
select count(*) filter (where line ~ '^[+-]' and line !~ '^(\+\+\+|---)') changed_lines,
       count(*) filter (where line ~ '^[+-]\s*$' and line !~ '^(\+\+\+|---)') blank_changed_lines from l;

-- B3 every other state's comparisons (a checksum; run it for your own reference before and after, it must not move)
select j.name, count(*) documents, md5(string_agg(d.id::text||':'||coalesce(d.diff_from_previous_version,'<null>'), ',' order by d.id)) comparisons_md5
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
where j.name<>'South Dakota' group by 1 order by 1;
```
**Expected before (Mac replica read 2026-12-05; production holds the same 1,554 South Dakota documents per the third read):** B1 documents 1,554; enrolled_documents 314; enrolled_nonempty_comparisons 314; enrolled_comparison_chars 3,558,780; other_nonempty_comparisons 241; other_comparisons_md5 `ad2770e7189b1e8f4fc795d55f28cf25`. B2 changed_lines 63,166; blank_changed_lines 18,585. (B3 has no expected value; it is a before/after equality check.)
**Expected after Part B:** B1 documents 1,554; enrolled_documents 314; **enrolled_nonempty_comparisons 170** (144 Enrolled comparisons become the empty string: the Enrolled print is the same text as the one before it); **enrolled_comparison_chars 670,485**; other_nonempty_comparisons 241; **other_comparisons_md5 unchanged** (`ad2770e7...`). B2 **changed_lines 6,789; blank_changed_lines 0**. B3 every state's md5 unchanged.
**Expected dry-run and commit summary lines** (the comparison counts are measured on the replica with the same code path, `recomputed_diffs_for_documents`: 1,240 unchanged, 314 corrected, 0 nulled; the bills-checked and `is_bill_version` figures are the stored state read from the earlier South Dakota request, not measured by this run): `sd: [DRY RUN] 666 bills checked | unchanged=1240 corrected=314 nulled=0` (a comparison that becomes empty counts as corrected, not nulled); `is_bill_version: set=0 changed=0 not_a_version=332`; the `diff_baseline_id` line is not measured on the Mac (it needs the database path); report it as printed and tell me if it shows any baseline change, which I do not expect. The list has one row per document whose comparison or baseline would change: **expect 314 rows, all of note `Enrolled`**. A row for any other note is a finding.

## Gates before Part B (stop on any miss, say which)
* **G1 code:** Part A1 passed; the dry run ran from that worktree.
* **G2 dry run equals expected:** unchanged=1240, corrected=314, nulled=0, 314 list rows all Enrolled, not_a_version=332. Anything else: report, change nothing.
* **G3 baselines:** Part A2's numbers equal the expected-before line.
* **G4 South Dakota not running:** no South Dakota scrape, load, archive or LegBot run (a ddp-sync job for South Dakota in the last 10 to 12 minutes; the per-state lock). Other states' runs do not matter.
* **G5 window:** **not Sunday 02:00 to 04:30 UTC** (`sd` has a scheduled weekly run Sunday 02:00 UTC; every weekly state starts then), and not within the hour before a nightly start (WA 02:30, USA 03:00, PA 04:00). The recompute reads and rewrites one column of 314 rows of one state and computes in seconds on the Mac (the database writes were not timed there); leave a margin anyway.
* **G6 restore point:** record "now" (UTC) as the restore point (the host cannot read the RDS latest restorable time). **Rollback:** the recompute is deterministic, so rerunning `recompute-diff-order sd --session 2026 --commit` from a worktree at the previous core commit (`5ad51e84`, which reproduces all 1,554 stored comparisons) puts the 314 old comparisons back exactly; say if you would rather keep a pre-image of the 314 rows (`id`, `diff_from_previous_version`, about 3.5 MB) in a file outside the repo before the commit, and keep it until Ramon accepts.

## Stop rules
One run; **no retry** on an error; a single traceback, a bills-checked count other than 666, a `corrected` count other than 314, or a list row for any note other than `Enrolled`: stop, report, change nothing. Do not hand-edit a row.

## Not authorized
Any other state, session or `all`; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo` or any option beyond `--session 2026`, `--list` and `--commit`; **`backfill-motion-classification.py`** (never for South Dakota); a scrape, a load, a re-read, `refresh-extraction`, an archive run; a people load; a manifest, timing, `status`, `replica_routing`, `legbot_replica` or `archive.enabled` change; a ddp-sync, broker, api-v3 or image restart, rebuild or deploy; session rows; any scorecard command; LegBot (manual or hooked); Voatz. Part B without a go note. Editing the production checkout's core.

## What I check on the Mac side afterwards
That the replica (after its next refresh) shows B1 to B3 as above; that about ten South Dakota Enrolled comparisons, read by eye, show only real changes and line wrapping, with no blank line, cover or certification line; that `quality_check.py --structural sd` (core main) and `validate_bill_stages --jurisdictions sd` are unchanged (asc 604; Passed one chamber 287, both 244, Signed 240); that no other state's comparisons moved; and the LegBot dev sample of South Dakota Enrolled summaries (OPEN-987, a separate step with its own request). The re-wrapping that remains in the Enrolled comparisons (about 52 of the 170 non-empty ones differ only in line wrapping) is not part of this request.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
