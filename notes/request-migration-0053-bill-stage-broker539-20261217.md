# REQUEST (NOT A GO): migration `data.0053_bill_stage` (BROKER-539), in this order: Mac replica columns by hand, then RDS on its own go, then an image on core main, then api-v3 and ddp-sync at that core, then the stage fill, then 0054. 2026-12-17 (Mac side, State Specific Handling)

**Why now.** openstates-core #329 (the stage lift, with migration 0053) and #330 to #332 are merged; core main is `a14c8ead`.
* The importer on core main sets four new bill columns on every bill it loads (`update_bill_fields`). **An image built at core main against a database without 0053 fails at its first bill, so every state's nightly would break.** (Same shape as the 11-16 hold for 0051.)
* Hence: **no scrapers image, no api-v3 build and no ddp-sync build at core main until the status note of step 2 below confirms 0053 on RDS.** The registered image v219 (core `a360fde5`) does not know the columns and is unaffected, and so are tonight's nightlies.
* 0054 (one index on `stage_group`) is a separate migration, applied by hand AFTER the fill; no image needs it.

**What it is.** Four new optional columns on `opencivicdata_bill`, no default, no index, no constraint (from `0053_bill_stage.py`):

| column | type |
|---|---|
| `stage` | `varchar(20)` null |
| `stage_number` | `smallint` null |
| `stage_group` | `varchar(20)` null |
| `stopped_in` | `varchar(20)` null |

Each is a catalog-only change (no table rewrite). Existing rows stay NULL until the guarded fill (`os-text-extract fill-bill-stage`, a later step with its own go) or the next import computes them. Nothing a person sees changes by the migration alone.

This follows the 0052 precedent: request `1f1e6920`, Mac status `d4e0419d`, RDS status `debec5bb`.

## Step 1 (Mac side; waits on Ramon's go): the Mac read copy gets the four columns first
The read copy is a logical replica: a column RDS gets before the copy has it makes the copy's apply worker fail. So the copy gets them first, by hand, in one transaction:
```sql
BEGIN;
SET LOCAL lock_timeout = '5s';
ALTER TABLE opencivicdata_bill
  ADD COLUMN stage varchar(20) NULL,
  ADD COLUMN stage_number smallint NULL,
  ADD COLUMN stage_group varchar(20) NULL,
  ADD COLUMN stopped_in varchar(20) NULL;
COMMIT;
```
* Run by the Mac-side session (State Specific Handling) with its own docker exec into the replica's database container, as for 0051 and 0052. If it times out on the lock, retry once a minute later, then stop and report.
* **Before (read only), on the copy:** the four columns are absent; `SELECT count(*) FROM opencivicdata_bill` is **245,982** on 2026-12-17 (record the number at the time); latest `data` migration on the copy's `django_migrations` is `0052_relatedbill_ddp_relation_label`.
* **Checks after:** the four columns exist with the types above, all nullable; `SELECT count(*) FILTER (WHERE stage IS NOT NULL OR stage_number IS NOT NULL OR stage_group IS NOT NULL OR stopped_in IS NOT NULL) FROM opencivicdata_bill` is 0; the bill count is unchanged; the copy's subscription worker is running with 0 apply errors and its position still advancing; the Mac api-v3 answers a bill list and one bill detail 200.
* The Mac side posts these on this branch as `status-...` before step 2. **After RDS has the columns,** `sync-structure.sh --dry-run` must report nothing to add for the bill table.

## Step 2 (prod agent, its own GO): migrate RDS
1. **Gates:** no archive, text-extract, recompute or import running (0 ddp-sync pipeline lines in the last 10 minutes, 0 running `ddp-scrapers` tasks); step 1's status note exists; record the latest `data` migration (expected `0052_relatedbill_ddp_relation_label`), that the four columns are absent, and the bill count. That is the restore point. Do not start within 15 minutes of a nightly's scheduled start.
2. **Apply** as for 0052: core `a14c8ead` in a throwaway worktree on `PYTHONPATH` with the host venv, through core's `init_django()`; print `sqlmigrate data 0053_bill_stage` first (expect four `ALTER TABLE "opencivicdata_bill" ADD COLUMN ... NULL` statements with the types above and no DEFAULT); then `migrate data 0053_bill_stage` ONLY (not 0054; the worktree contains both files, so name the target); `SET lock_timeout = '5s'` first; on a timeout retry once a minute later, then stop and report.
3. **After (read only):** the four columns exist with the types above, nullable, 0 non-null values; the bill count equals the gate's count; latest `data` migration `0053_bill_stage` and nothing else new; EC2 api-v3 `/bills?jurisdiction=us&per_page=1` and one bill detail answer 200 and `/healthz` 200; the Mac side confirms the subscription is still streaming.
4. Post a short status note with these values. **It lifts the image hold.**

## Step 3 (the PM builds, only after step 2's status note): an image on core main
A scrapers image at core `a14c8ead` or later (the NE/ME/IL v220 plan note pins core `a360fde5` instead until this step is done; the two plans must agree before a build). The drift check then shows api-v3 and ddp-sync behind the image's core until step 4.

## Step 4: api-v3 and ddp-sync at the image's core
EC2 api-v3 rebuilt at the image's core pin (then the stage fields of api-v3 #92 and the `stage_group` filter of #93 can ship; until the fill they answer NULL / match nothing), ddp-sync image rebuilt at the same core, the Mac api-v3 with `refresh-api-v3.sh`.

## Step 5 (own go, later): the stage fill, then 0054
`os-text-extract fill-bill-stage STATE` (core #330), state by state in the order of the fill plan, each with its own dry run and go; **0054 (the index) after the fill** (an index built before it is updated by every fill write). Both need their own request notes; nothing here authorises them.

## Risks, plainly
* **A short lock on the bill table.** Adding a column needs a brief exclusive lock on the biggest table; it is catalog-only, so it holds for milliseconds, but it must wait for any open transaction on that table, and queries queue behind it while it waits. The 5-second lock timeout and the gates (nothing running, away from nightly starts) bound that. Reads of bills can stall for those seconds at worst.
* **Replication lag:** none expected (0052 showed none); the copy's apply worker is the thing to watch in step 1 and after step 2.
* **Readers that list every column of the bill table** (a `SELECT *`): none known; 0052 added a column the same way with no break; not verified for every reader.
* **Nothing writes the columns until an image on core main runs or the fill is run**, so until then the columns stay NULL.

## Undo
`ALTER TABLE opencivicdata_bill DROP COLUMN stage, DROP COLUMN stage_number, DROP COLUMN stage_group, DROP COLUMN stopped_in;` and delete the `django_migrations` row `data / 0053_bill_stage` on RDS, **only while no image at core `a14c8ead` or later is registered and before the fill** (after the fill the values would be lost). The Mac copy keeps its extra columns harmlessly (do not drop them there).

## Not authorized
Any other migration (0054 included); building or registering an image at core main before step 2's status note; the fill; a scrape, archive, recompute or restore; api-v3 or ddp-sync builds at core main. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
