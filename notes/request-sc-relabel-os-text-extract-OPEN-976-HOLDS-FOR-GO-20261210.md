# REQUEST (Parts 0 and 1 read-only; the commit HOLDS FOR A GO NOTE, NOT A GO): `os-text-extract relabel sc` on production, expect 148 actions (OPEN-976, OPEN-1429). 2026-12-10 (Mac side, Website Upgrades session)

**This is not a go and I quote none.** Parts 0 and 1 are read-only. **Part 2 (the one write) holds until a go note in your session that names this file and South Carolina.** No hostnames or secrets are in this note. No South Carolina relabel request existed on the ddp-open-states, ddp-sync or ddp-broker-py ops-handoff branches when I wrote this (I searched all three for "relabel sc" and "expect 148"; the only mentions are the two update notes that list it as a later, separate step: `update-core-bump-d09c2c4c` and `update-v160-registered-exact-shas`).

## What I need from you
1. **Part 0 (read-only):** prove the code on the host, paste the baseline numbers, check the gates.
2. **Part 1 (read-only):** run the dry run once and paste the exact lines. Do not commit.
3. **Part 2 (the write):** only after a go note naming this file. Until then, stop after Part 1 and wait for my `reply-verified`.

## Why (plain words)
South Carolina's stored action lines "Introduced, adopted, sent to Senate" (98) and "... sent to House" (50) carry the labels `introduction, passage`. Core PR #261 (OPEN-1429) drops `introduction` and keeps `passage` for exactly those lines. The code is already in the pin, but a code fix reaches stored rows only when South Carolina is next imported or when `relabel sc` writes it. The stage reader (the alert engine) then stops treating a bill's first line as a second reading step: the PR's replay over all 4,046 stored bills measured `passed_both_without_passed_one` 37 to 9 and 147 bills' stage sequences changed (119 change final stage: 113 "Introduced" to "Passed one chamber", 6 "In committee" to "Passed one chamber"). **Ramon accepted that 119-bill stage effect** (relayed by the PM; quoted in `update-core-bump-d09c2c4c`). Those are the PR author's figures; the Mac-side re-run after the commit is mine (Part 3).

## The code
* **Core `fcb67055972deb2b5c3d79d3a90373c826267dbc`** (the live combined pin; it carries #261 `ddp_states/sc.py classify_action`). The command reads the state's rule from the core on the host's `PYTHONPATH`/venv: run it from the live core (the pin), or from a throwaway worktree made with exactly `git archive fcb67055972deb2b5c3d79d3a90373c826267dbc openstates`, never `ddp/main`.
* **Prove the rule is present (paste the lines):** `/opt/openstates-core/DDP_CORE_COMMIT` (or your worktree's `git rev-parse HEAD`) equals the full pin; `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` exits 0; `grep -c "Introduced, adopted, sent to" openstates/ddp_states/sc.py` prints **3** (what I read at the pin on the Mac).

## Part 0 (read-only, now)
0a. The code proof above.
0b. **Gates:** nothing in flight (no South Carolina scrape, import or archive; no recompute, load, rebuild or restart for any state); no ddp-sync job in the last 10 to 12 minutes; 0 running scraper tasks (South Carolina is weekly: Sunday 02:00 UTC; also avoid the 12-10 nightlies wa 02:30, usa 03:00, pa 04:00 and the hours after each start, and any first scrape of another state that is running). Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time).
0c. **Baselines on the production database, exact read-only SQL** (what the Mac replica read on 12-10 02:08 UTC is in the comments; yours win, a different number is a finding, not a fix):
```sql
-- South Carolina sessions and bills: Mac 2025-2026 only, 4046 bills (the three broker session rows are the broker's, not these tables)
select s.identifier, count(*) from opencivicdata_bill b
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id like '%state:sc/%' group by 1;

-- the 148 lines: Mac 2025-2026, 147 bills, 148 actions, all {introduction,passage}  (98 "Senate" + 50 "House")
select left(a.description,32), a.classification::text, count(*), count(distinct a.bill_id)
from opencivicdata_billaction a join opencivicdata_bill b on b.id=a.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id like '%state:sc/%'
  and (a.description like 'Introduced, adopted, sent to Senate%' or a.description like 'Introduced, adopted, sent to House%')
group by 1,2;       -- Mac: Hou.. {introduction,passage} 50 / 49 bills ; Sen.. {introduction,passage} 98 / 98 bills

-- all South Carolina actions and those labelled both: Mac 18548 actions, 4046 bills, 1669 labelled introduction+passage
select count(*), count(distinct a.bill_id),
  count(*) filter (where 'introduction'=any(a.classification) and 'passage'=any(a.classification))
from opencivicdata_billaction a join opencivicdata_bill b on b.id=a.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id like '%state:sc/%';
```
**Read this before the dry run:** 1,669 South Carolina actions carry both labels, but only **148** are changed by the rule. The other 1,521 are "Introduced and adopted" (1,400) and "Introduced, adopted, returned with concurrence" (121) lines (Mac numbers): they keep `introduction, passage` on purpose (#261 touches only the two "sent to" lines). Do not read 1,669 as the expected count.

## Part 1 (read-only dry run, once; no `--commit`)
`PYTHONPATH=<core at the pin> os-text-extract relabel sc --dry-run --list <lasting path>/sc-relabel-dry-core-fcb67055-20261210.csv`
**Expected exactly (my Mac-replica dry run on 12-10 about 02:09 UTC at the pin, database = the Mac replica, core exported with `git archive fcb67055...`):**
```
sc: [DRY RUN] actions changed=148 unchanged=18400 | bills changed=0 unchanged=0
  action: introduction, passage -> passage: 148
  bills whose computed fields would change: first_action_date=0 latest_action_date=0 latest_action_description=0 latest_passage_date=0
```
List file: 148 rows plus a header (149 lines on the Mac; its md5 on the Mac was `a8c9fa819ecbf43aec9b4923a089a8a7`). Production's `unchanged` may be higher if South Carolina was scraped since; **`changed` must be 148**, and the md5 may differ only if the stored ids differ. Paste the exact lines, the list's row count and md5. **Stop and report (do not commit, do not edit `--expect`) if:** `changed` is not 148; any `bills changed` other than 0; any label change other than `introduction, passage -> passage`; the output names another state; a traceback or timeout; Part 0a not as above.

## Part 2 (the write: HOLDS for Ramon's go; a go note will name this file and South Carolina)
This is the plan's silent window (`PLAN-state-specific-handling.md`), because the commit moves `updated_at` on the 147 bills and the broker's bill-event check reads that. South Carolina is not switched on in the broker (three session rows exist since 12-10, 0 bills), so I expect no events, but check, do not assume.
1. **Before:** report whether a scheduled broker bill-event task (`check_openstates_bill_events`) exists now; if it does, switch it off for the window, and rule out a signalled or running check for South Carolina (`recheck_requested` false on its watermark row, or none exists). Pause any pending ddp-sync restart.
2. **Commit** (one run, all-or-nothing, never retry with another `--expect`):
`PYTHONPATH=<core at the pin> os-text-extract relabel sc --commit --expect 148 --list <lasting path>/sc-relabel-commit-core-fcb67055-20261210.csv`
Expected: `sc: [COMMITTED] actions changed=148 ... | bills changed=0 ...` and `action: introduction, passage -> passage: 148`. Paste the lines, the list's row count and md5.
3. **Second dry run:** `relabel sc --dry-run --list <new name>`: expect `actions changed=0`.
4. **After:** if the bill-event task was off, clear South Carolina's `bootstrapped_at` (if a watermark row exists), switch the task back on, report that 0 bill events were published for South Carolina since step 1; resume anything paused.
5. **Read-back SQL (read-only):** the second Part 0c query again: both "sent to" groups must now read `{passage}`, with the same counts 50 / 49 bills and 98 / 98 bills; the third query: the "labelled both" count falls from 1,669 to **1,521** (Mac numbers; production = its Part 0c value minus 148).
6. **Rollback, only if Ramon asks:** `PYTHONPATH=<core at the pin> os-text-extract relabel sc --undo <lasting path>/sc-relabel-commit-core-fcb67055-20261210.csv --commit --list <lasting path>/sc-relabel-undone-core-fcb67055-20261210.csv`, then step 4. The restore point you recorded is the last resort and is Ramon's call.

## Not authorized
Any other state, `all`, or another `--expect`; a South Carolina rescrape, re-import, refresh, people load, `recompute-diff-order`, or `relabel-non-bills`; any `--session` run; the manifest rollout (#687 or any); the broker release, session rows, `replica_routing`, scorecard steps, LegBot, Voatz, timing entries, switch-on; any rebuild, restart or image change; a core other than the pin; any value or secret in a reply.

## What I check on the Mac side afterwards (Part 3; mine; no production access)
After the replica catches up I re-run: (1) Part 0c's queries (both groups `{passage}`, 1,521 left labelled both); (2) `validate_bill_stages sc` through the dev broker against the replica, expecting `passed_both_without_passed_one` **9** (it was **37** on 12-07, measured on 4,037 bills; the PR's replay says 37 to 9 over 4,046), 147 bills' sequences changed, final-stage movement 113 Introduced to Passed one chamber and 6 In committee to Passed one chamber (119); no signature or lost-motion line counted as passage; (3) Stage 3: `quality_check.py --structural sc` with core exported from the pin, expecting the 12-08/09 result unchanged (4 of 5 pass, 0 failures); (4) the govbot check (`quality_check.py --coverage sc 2025-2026`, dummy API key): Tier 1 still 4,046 = 4,046 and no new Tier 2 kind. I post `reply-verified-sc-relabel` before anything builds on it, and the result on OPEN-976 and OPEN-1429.

## PROPOSED pop-up wording for Ramon (PROPOSED, NOT a go; nothing here is a go until he answers in his own session)
"South Carolina: 148 old bill-history lines say a bill both 'introduced' and 'passed' when it was only sent to the other chamber. The fix is already in the code; this step writes it into the stored lines. It changes only the labels on 147 bills (no bill, vote or text); you approved the effect on 119 bills' stage (Introduced to Passed one chamber) earlier. A dry run showed exactly 148 and 0 bills changed; it can be undone. Run it for real? (Recommended: yes, in a quiet window, after the dry run on production reads 148.)"

## Not verified
Production's numbers (everything above is the Mac replica's, last South Carolina bill update 12-08 19:43 UTC); the stage figures 37 to 9 and 119 (the PR author's replay; I did not re-run `validate_bill_stages` today); whether a bill-event task is scheduled on production; the host's `os-text-extract relabel` option spelling beyond the Virginia, Utah and Arizona precedents (`--dry-run`, `--commit --expect N`, `--list`, `--undo`).

Tickets: OPEN-976, OPEN-1429 (PR #261); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
