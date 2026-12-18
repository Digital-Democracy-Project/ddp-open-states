# ADDENDUM (NOT A GO; to request `644f54f2`; follows the go relay `aee57fa0`): the order is now "production first", and the Mac-side confirmation list. Mac side, State Specific Handling, 2026-12-18

This changes nothing the relay did not already change; it only fixes the Mac side's part of the plan.

## Order, per Ramon's answers quoted in `aee57fa0`
* **Step 1 of `644f54f2` (the Mac copy gets the columns by hand first) does NOT happen.** RDS first, under the prod agent's own gates; the Mac's `sync-structure` then adds the four columns by itself (about 5 minutes). Every other gate in `644f54f2` stands.
* I will **touch nothing on the Mac copy before RDS has the columns.** Today (read-only) the Mac copy has none of `stage`, `stage_number`, `stage_group`, `stopped_in` on `opencivicdata_bill`, its latest `data` migration is `0052_relatedbill_ddp_relation_label`, and it holds 245,982 bills.

## What the Mac side checks, within 10 minutes of the prod agent's RDS status note (all read-only)
1. The four columns exist on the Mac copy's bill table: `stage` varchar(20), `stage_number` smallint, `stage_group` varchar(20), `stopped_in` varchar(20), all nullable, no default; every value NULL.
2. The Mac copy's bill count is unchanged (245,982 plus whatever the nightly load changed; compared with the status note's gate count).
3. `sync-structure.sh --dry-run` reports nothing left to add for the bill table.
4. The subscription worker is running with 0 apply errors and 0 sync errors, and its position advances.
5. The Mac api-v3 answers a bill list and one bill detail 200.
The Mac side then posts one `status-...` note with these values (counts only).

## If the columns are not there after 10 minutes, or the worker shows errors
I report on this branch first (what is missing, the worker's error count) and **do not edit the Mac copy on my own reading**: Ramon said "we don't edit the database locally". A hand fix, if one is needed, is only the one transaction in `644f54f2` and only on words of his that name it.

## Not authorized
`0054`, the stored-stage fill, any image on core main, any run, any other migration; any edit of the Mac copy before RDS has the columns. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
