# REQUEST (Parts A and B read-only, no go needed; Part C and Part D HOLD for Ramon's own go; NOT A GO): Minnesota `mn.ts` read and `recompute-diff-order mn` dry run (OPEN-1028, OPEN-1181, OPEN-1352). 2026-12-07

Written by the Onboard New States session (OPEN-146, Minnesota OPEN-1028). **Nothing here is a go.** Ramon has not given a go for either part below that writes. Parts A and B change nothing. I quote no go.

## What I need from you
1. **Part A, `mn.ts` read-only (gate for ddp-open-states #607 / OPEN-1181).** In the scraper-memory store (the same place your Wyoming read used), read the watermark marker for the key `mn` (`mn.ts`): its value and its last-modified time, and say whether the 12-06 load printed "watermark promoted (SYNC-226)" for run `mn-d0f1862ef795`. Expected: a time of about 2026-12-06 02:00Z (SYNC-227: the time the collect STARTED). If it is absent, older than 12-06 00:00Z or unparseable, say so exactly; do not change it. Paste the last Minnesota completion record (mode, time, status, objects, failed). Also: the next Minnesota scheduled start (expected Sunday 2026-12-13 02:00 UTC) and the manifest commit the host holds today for `mn` (`status`, `scrape.start_filter`; expected `scraping` and `false`).
2. **Part B, `recompute-diff-order mn` dry run (writes nothing).** (a) Throwaway worktree of the openstates-core fork at `fec877eb3a58e9e4613b16a250b675c395321d53` (core main with OPEN-1352 / core #250, merge `2a1ffab1`, the "Introduction" note gets the Introduced stage; your note d8d56f1 says it is live). Show it has the rule: `git merge-base --is-ancestor 2a1ffab1 fec877eb3a58e9e4613b16a250b675c395321d53` exits 0, and `python -c "import openstates; print(openstates.__file__)"` with that worktree on `PYTHONPATH` prints a path inside the worktree. (b) Baseline SQL B1 below on the production database; paste the numbers. If they differ from the expected-before line, report and stop. (c) With the worktree on `PYTHONPATH`: `os-text-extract recompute-diff-order mn --list <FILE-IN-A-NEW-EMPTY-DIR> --dry-run` (the default is a dry run; do NOT pass `--commit`, `all`, `--flags-only` or `--baseline-only`). Paste every summary line exactly and the list's row count. Then **stop and wait**.
3. **Part C, the recompute commit. HOLDS until a separate `go-` note quoting Ramon's own words naming Minnesota.** Not asked now.
4. **Part D, the manifest rollout of #607 (`mn` `scrape.start_filter` false to true). HOLDS.** #607 is a draft and unmerged (head `c050dd8c`); it needs a review merge and Ramon's own go. Not asked now; Part A is its evidence.

## What this does and why (plain words)
Minnesota's first load finished 12-06 (10,588 bills, 710 vote events, 11,794 documents; your note ab4eb0f). Its Stage 3 version-stage gate failed on the Mac copy because 10,565 versions carry the note "Introduction", which had no stage. Core #250 fixed the stage reading (gate now 21 of 11,794 unstaged, 0.2%, on the Mac replica with core `fec877eb`). The stage is read from the note each time; what `recompute-diff-order mn` stores is the comparison (`diff_from_previous_version`), its baseline and the `is_bill_version` flag. So the stored comparisons must be recomputed for the new stage to take effect. Only Minnesota changes. Part A tells me whether the first incremental run (Sunday 12-13) will start from the right time; if `mn.ts` is wrong, flipping `start_filter` could make that run skip or re-read a window.

## Expected numbers (Mac replica, read 2026-12-07; production should hold the same, not verified)
**B1 baseline, Minnesota (SQL below):** documents 11,794; bills 10,566; comparison_null 11,364; comparison_empty 23; comparison_nonempty 407; with_baseline 430; flag_unset 0; flag_not_a_version 0; versions 11,794.
**Dry run on the Mac replica (my run, same core commit via PYTHONPATH, `--dry-run`):** `mn: [DRY RUN] 10566 bills checked | unchanged=11018 corrected=776 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=776 changed=0 cleared=0`. If yours differs, report both sets of lines; a different `corrected` is not by itself a stop, a nonzero `nulled` or `not_a_version` is.

```sql
-- B1 Minnesota: documents, stored comparisons, baselines, flags
with mn as (select d.* from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
            join opencivicdata_legislativesession s on s.id=b.legislative_session_id
            where s.jurisdiction_id like '%/state:mn/%')
select count(*) documents, count(distinct bill_id) bills,
       count(*) filter (where diff_from_previous_version is null) comparison_null,
       count(*) filter (where diff_from_previous_version = '') comparison_empty,
       count(*) filter (where diff_from_previous_version <> '') comparison_nonempty,
       count(*) filter (where diff_baseline_id is not null) with_baseline,
       count(*) filter (where is_bill_version is null) flag_unset,
       count(*) filter (where is_bill_version is false) flag_not_a_version,
       count(distinct (bill_id, version_note, version_date)) versions
from mn;
-- B2 every other state's comparisons (a checksum; keep it before and after Part C, it must not move)
select j.name, count(*) documents,
       md5(string_agg(d.id::text||':'||coalesce(d.diff_from_previous_version,'<null>')||':'||coalesce(d.diff_baseline_id::text,''), ',' order by d.id)) comparisons_md5
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
where j.name<>'Minnesota' group by 1 order by 1;
```

## Part C (held, described so the request is complete)
Gates before any write: code is core `fec877eb` as proven in B(a); a rollback point (you cannot read the RDS latest restorable time, so record "now"); no ddp-sync job for Minnesota running and none in the last 10 to 12 minutes; not within Sunday 02:00 UTC onward windows; B1 equals the baseline you pasted. Command: `os-text-extract recompute-diff-order mn --commit --expect <the dry run's corrected count> --list <FILE>` only if the dry run shows `nulled=0` and `not_a_version=0`; one state; stop after it and wait for my `reply-verified-` note. Mac-side check afterwards: documents unchanged at 11,794; nonempty comparisons and baselines equal your note; B2 checksums unchanged; Stage 3 gate still passes.

## Not authorized
Any write; `--commit`; any state other than Minnesota; `all`; a scrape, collect, load or archive trigger; a manifest pull or rollout; a ddp-sync or api-v3 restart or rebuild; changing `mn.ts`; any value or secret in a reply.

Tickets: OPEN-1028, OPEN-1181, OPEN-1352.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
