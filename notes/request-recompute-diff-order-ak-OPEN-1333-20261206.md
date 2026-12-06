# REQUEST (Part A and B read-only, no go needed; Part C commit HOLDS for Ramon's own go; NOT A GO): Alaska `recompute-diff-order ak`, dry run first (OPEN-1333, OPEN-978). 2026-12-06

Written by the Onboard New States session (OPEN-978). **Nothing here is a go.** Ramon has not given a go for the dry run or for the commit. Parts A and B change nothing; Part C writes and starts only on a `go-` note that quotes Ramon's own words naming Alaska.

## What I need from you
1. **Part A1, prove the code (read-only).** Make a throwaway worktree of the openstates-core fork at `a2714461ffbd713fe34e1af6b2d59da9a339070f` (the merge of core PR #246, OPEN-1333, Alaska's version-stage rule; it sits on top of #245 `e2789230` and #244 `7b94ea56`). Show that it has the rule: `openstates/ddp_states/ak.py` exists and contains `version_name_kind`; `git merge-base --is-ancestor e2789230 a2714461ffbd713fe34e1af6b2d59da9a339070f` exits 0; and `python -c "import openstates; print(openstates.__file__)"` with that worktree on `PYTHONPATH` prints a path inside the worktree. Also say, read-only, that scrapers image v142 (ECR tag `v142`, `ddp-scrapers:141`, `ddp-scrapers-db:68`, `ddp-scrapers-ca:31`, registered by the PM; see `registered-scrapers-image-v142-...-20261206`) carries core `a2714461ffbd713fe34e1af6b2d59da9a339070f` in `/opt/openstates-core/DDP_CORE_COMMIT` if you can read it from your host; if you cannot, say "not read".
2. **Part A2, baselines (read-only).** Run SQL A1 and A2 below on the production database and paste the numbers. Compare with the expected-before line (read from the Mac replica on 12-06). If they differ, report and stop.
3. **Part B, dry run (writes nothing).** With the worktree from item 1 on `PYTHONPATH`: `os-text-extract recompute-diff-order ak --list <FILE-IN-A-NEW-EMPTY-DIR> --dry-run` (the default is a dry run; do **not** pass `--commit`, do not use `all`, do not pass `--flags-only` or `--baseline-only`). Paste every summary line exactly, the list's row count, and a count of the list rows by `version_note` (counts and identifiers only). Then **stop and wait**.
4. **Part C, the commit. HOLDS until a separate go note from Ramon.** Not asked yet. It is described below so the request is complete; do not run it on this note.
5. **Pins: nothing to rebuild.** Please report (read-only) the core commit each of ddp-sync and api-v3 runs now, so I can record it. The recompute does not need them moved first (the evidence is in the next section). A rebuild of api-v3 and ddp-sync at `a2714461` is a separate go of Ramon's (exact 40-hex), not asked here.

## What this does and why
Alaska's 857 bills (34th Legislature) have 1,529 stored versions on the Mac replica. Until #246 the stage reader knew only a few Alaska note shapes: **1,331 of 1,529 versions (87.1%) had no stage** (the Stage 3 ceiling is 5.5%), and 196 of 850 bills had versions out of the legislature's letter order. A version with no stage gets no comparison. #246 gives Alaska's names a stage (bare bill name = introduced; `CS`/`SS`/`HCS`/`SCS` or ` am` = amendment; `CCS` = chamber passage + 0.25; `Enrolled` already had one) and orders versions by the site's version letter. Measured on the replica with the real gate function: **4 of 1,529 (0.3%) have no stage after** (850 introduced, 467 amendment, 196 final, 12 chamber passage, 4 unknown: the bare names with a bracketed note HCR 7(fld H), SCR 3(fld H), SCR 15(fld S), HCR 12(fld H), left unknown on purpose); **1,327 Alaska version names change stage**; no other state changes (45,232 name pairs in 34 jurisdictions); letter-order disagreements 196 bills before, 0 after (PR #246 body).
The stage itself is **not stored**: it is read from the note each time. What `recompute-diff-order ak` stores is the comparison (`diff_from_previous_version`), its baseline (`diff_baseline_id`) and the `is_bill_version` flag. So the 1,327 name changes show up in the stored data as **new comparisons for versions that had none**, not as 1,327 rewrites.

## Do the pins have to move first? No.
* The command takes its core from `PYTHONPATH` (the worktree) and its database from `init_django()` (`DATABASE_URL`, optionally resolved live with `RESOLVE_RDS_LIVE=true`, `openstates-core/openstates/utils/django.py:9-35`); it does not look at ddp-sync's or api-v3's core. The Alaska rule is therefore applied when the worktree is on the path.
* api-v3 reads the stage at read time (`api-v3/api/bills.py:250` and `:315`, `api-v3/api/search_projection.py:325`) and reads the stored comparison, baseline and flag from the rows (`bills.py:160-221`). ddp-sync never classifies a stage; it walks api-v3's array (`ddp-sync/src/ddp_sync/pipelines/session_pipeline_runner.py:630-634`). So until api-v3 is rebuilt at `a2714461`, api-v3 on `e2789230` still calls Alaska's versions unknown at read time even after the rows are stored; the website and LegBot see the full effect only after that rebuild. That is a later step, not a gate for the recompute.
* The pin check (`check-core-pin-drift.py`) compares the image core, api-v3 and the ddp-sync loader. It will report `a2714461` (image) against `e2789230` until both are rebuilt. Its own release order says: "the image, then any stored recompute, then api-v3 and ddp-sync" (`check-core-pin-drift.py:205-206`). So the recompute comes before the pin rebuild by design.

## Baselines: exact read-only SQL (Part A2, and again after Part C)
```sql
-- A1 Alaska 34th Legislature: documents, stored comparisons, baselines, flags
with ak as (select d.* from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
            join opencivicdata_legislativesession s on s.id=b.legislative_session_id
            where s.jurisdiction_id like '%/state:ak/%' and s.identifier='34')
select count(*) documents, count(distinct bill_id) bills,
       count(*) filter (where diff_from_previous_version is null) comparison_null,
       count(*) filter (where diff_from_previous_version = '') comparison_empty,
       count(*) filter (where diff_from_previous_version <> '') comparison_nonempty,
       count(*) filter (where diff_baseline_id is not null) with_baseline,
       count(*) filter (where is_bill_version is null) flag_unset,
       count(*) filter (where is_bill_version is false) flag_not_a_version,
       count(distinct (bill_id, version_note, version_date)) versions
from ak;

-- A2 every other state's comparisons and baselines (a checksum; keep it for yourself before and after, it must not move)
select j.name, count(*) documents,
       md5(string_agg(d.id::text||':'||coalesce(d.diff_from_previous_version,'<null>')||':'||coalesce(d.diff_baseline_id::text,''), ',' order by d.id)) comparisons_md5
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
where j.name<>'Alaska' group by 1 order by 1;
```
**Expected before (Mac replica, read 2026-12-06; production should hold the same, not verified):** A1 documents 1,529; bills 850; comparison_null 1,527; comparison_empty 0; comparison_nonempty 2; with_baseline 2; flag_unset 0; flag_not_a_version 0; versions 1,529. A2 has no expected values (a before/after equality check).
**Expected after Part C (derived from the dry run below):** documents 1,529; comparison_null 854; comparison_empty plus comparison_nonempty 675 together (2 old + 673 new; how many of the 673 are the empty string is not measured); with_baseline 675; flag_unset 0; flag_not_a_version 0. A2 every state unchanged.

## Part B: expected dry-run lines
Measured on the Mac replica with core `a2714461` on `PYTHONPATH` (a dry run; wrote nothing there):
```
ak: [DRY RUN] 850 bills checked | unchanged=856 corrected=673 nulled=0
ak: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
ak: [DRY RUN] diff_baseline_id: set=673 changed=0 cleared=0
  change list: <FILE> (673 documents)
```
The list should have **673 rows, every one `comparison` = `new`, every one with an empty old baseline**, and 673 distinct version notes (nothing repeats). **Note for whoever compares this to "about 1,327":** 1,327 is the number of version *names* that gain a stage; the comparisons the recompute writes are the 673 versions that have an earlier version in the same bill to be compared with (the first version of each bill has none). If the production dry run prints a different `corrected`, a row with `corrected` or `nulled` in the comparison column, a changed or cleared baseline, or any `is_bill_version` change, **post it and stop; do not guess why.** The only other-state expectation: none touched (the command only reads `ak`).

## Part C (HOLDS for a go note): the commit
Only after Ramon's own go naming Alaska, quoted in a `go-` note. The same command from the same worktree with `--commit` and the same new `--list` path (an existing list or `.partial` file stops the command), once, no retry. **Gates before it (stop on any miss and say which):**
* **G1 code:** Part A1 passed; the dry run ran from that worktree at `a2714461ffbd713fe34e1af6b2d59da9a339070f`.
* **G2 dry run equals expected:** `unchanged=856 corrected=673 nulled=0`, baseline `set=673 changed=0 cleared=0`, `not_a_version=0`, 673 list rows all `new`. Anything else: report and change nothing.
* **G3 baselines:** Part A2's A1 numbers equal the expected-before line.
* **G4 nothing in flight touching Alaska:** no Alaska scrape, archive, import or manual job running, and **no ddp-sync job for `ak` started or finished in the last 10 to 12 minutes** (read ddp-sync's job list).
* **G5 rollback point:** you cannot read the RDS latest restorable time, so record "now" (UTC, to the second) in your note as the restore point, and keep the `--list` file (it names every document id it wrote; all 673 were null before, so the way back is to set `diff_from_previous_version` and `diff_baseline_id` to null for those ids, which would be a separate request; this command has no undo flag for the comparison pass, not verified beyond reading its options).
Then post the three summary lines and the list's row count, run A1 and A2 again, and **stop until I post `reply-verified-...`.**

## Not authorized (do not do)
`--commit` on this note; any other state; `all`; `--flags-only` or `--baseline-only`; a scrape, rescrape, probe, refresh or archive run; a restart; a rollout or manifest change; an api-v3 or ddp-sync rebuild; any session-row, timing or `status` change; anything beyond the numbered asks. No hostnames, secrets or connection strings in the reply.

## What I check on the Mac side afterwards
After Part C: (1) the Stage 3 re-run, `quality_check.py --structural AK` against the Mac replica with core `a2714461` on `PYTHONPATH`, expecting **version-stage coverage 4 of 1,529 (0.3%) without a stage** against the 5.5% ceiling (it reads stages from the stored notes, so it already shows this before the commit; the commit proves the stored side); (2) once the Mac replica has the rows, A1 and A2 against it, and that 673 comparisons are present and no other state moved; (3) a sample of about ten new Alaska comparisons read by eye (no struck text or header noise); (4) then the api-v3 and ddp-sync rebuild request at `a2714461` (Ramon's go), and the pin check afterwards. I record the numbers on OPEN-1333 and OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
