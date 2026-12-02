# REQUEST (NOT A GO): the Virginia relabel `--commit` (1,112 actions and 3 bills, core #222, OPEN-1080) and the checks after it. 2026-12-02 (Mac side, Onboard New States; OPEN-1078, OPEN-1080, OPEN-545)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words (his pop-up answer of 12-02 was **"Approve both (Recommended)"**: the relabel for real, and the changed counted votes on the 13 tracked bills stand as the rule). Nothing below is committed until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (the code, the dry run again, the baselines, the gates). Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (the silent window and the commit), then Part 2 (checks after).
3. Part 3 (my Mac-side checks) is mine; Part 2 gives me what I need for it.

## Why (plain words)
Virginia's stored actions carry no label on "Agreed to by House/Senate" lines, so a joint resolution that passed both chambers shows no passage vote. Core #222 (OPEN-1080) labels a chamber's "Agreed to by House/Senate" line as passage. A fix in the code reaches stored data only when the relabel pass writes it. Your dry run of 12-02 (`f5ffee8`) measured it on core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`: **actions changed=1112, bills changed=3**, all 1,112 action changes blank to `passage`; the 3 bills are two that become joint resolutions (HJ 34, SJ 31) and one that becomes a resolution (an SR), all in session 2027. Ramon approved it for real and approved the changed counted votes (13 tracked bills, 21 bill-chambers, 40 of 146 legislators affected, at most about 4 points each: figures as relayed to me by the Project Manager, which I did not re-measure today) as the rule.

**Why the numbers differ from what I first wrote (142, then 986 + 125 + 4):**
* **142 versus 1,112.** My first expectation of "about 142 joint resolutions" counted joint resolutions that reach "Passed both chambers" with no "Passed one chamber" (OPEN-1080's title). The relabel changes **action lines**, not only those bills' stages: State Specific Handling's reading (relayed by the Project Manager; I have not re-derived it) is that the docstring count of joint resolutions "Passed both chambers" is 1,111, plus 4 in 2027. The dry run reports only 3 bill-label changes; my reading (not verified) is that this is because the OPEN-545 bill-type rule (HR and SR are resolutions, HJ and SJ joint resolutions; core #123, scrapers #127) already labels almost every stored Virginia bill, so only 3 are left to change: that, not 142, is the number of bills the rule touches.
* **986 + 125 + 4 = 1,115, not 1,112.** Your list file holds **1,115 rows because it lists both kinds of change**: 1,112 actions and 3 bills (columns `kind`, `id`, `bill_id`, `identifier`, ...). All 3 bill rows are session 2027, so by my arithmetic the **action rows split 986 (2026) + 125 (2026S1) + 1 (2027) = 1,112**, and the list rows 986 + 125 + 4 = 1,115. This split is derived by me from your two numbers, not read from the file: **please confirm it from the list file, per session and per `kind`.** The relabel's `--expect` counts bills and actions together, so it is **1,115**, not 1,112.

## The code
* **Core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`** (merge #221; carries #218 to #222 and is the core of images v116 to v119). Merge `6e7ffa3c` (#222, `fix/OPEN-1080-va-agreed-to-by-passage`) and the rule commit `47500bac` ("OPEN-1080: Virginia labels a chamber's 'Agreed to by House/Senate' line as passage") are ancestors of it (I checked from the ddp remote, `git merge-base --is-ancestor`, exit 0). They are **not** in core `034a1d5c`, the core the live api-v3 and ddp-sync run (exit 1): that does not matter for this step, because `relabel` runs from a throwaway worktree on `PYTHONPATH`, as for the 12-02 dry run, not from api-v3.
* **Same worktree as the dry run:** a detached clone of core at `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` in a scratch directory, on `PYTHONPATH`, with the host venv. Do not use a newer core; if the dry-run worktree is gone, recreate it at that commit.
* **Proof the rule is present** (paste both lines): `git -C <worktree> rev-parse HEAD` equals `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`; `git -C <worktree> merge-base --is-ancestor 47500bac HEAD` exits 0; and `grep -n "Agreed to by" <worktree>/openstates/ddp_states/va.py` prints the #222 lines.

## Part 0. Read-only, now
0a. **Re-run the dry run** (no `--commit`) and keep its list (new file name, never overwritten):
`PYTHONPATH=<worktree> os-text-extract relabel va --dry-run --list <lasting path>/va-relabel-dry-core1a9c2728-20261202.csv`
Expected: `va: [DRY RUN] actions changed=1112 unchanged=65051 | bills changed=3 unchanged=4420`; `action: (none) -> passage: 1112`; `bill: bill -> joint resolution: 2`; `bill: bill -> resolution: 1`; computed fields `latest_passage_date=2`, the others 0 (these are the 12-02 lines; `unchanged` may be higher if Virginia was scraped since, **`changed` must not move**). Paste the exact lines, the list's md5, and its per-session and per-`kind` counts (expected: actions 986 / 125 / 1, bills 0 / 0 / 3).
0b. **Baselines on the production database (read-only):**
```sql
SELECT s.identifier, count(*) AS actions,
  count(*) FILTER (WHERE 'passage' = ANY(a.classification)) AS passage
FROM opencivicdata_billaction a
JOIN opencivicdata_bill b ON b.id = a.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:va/%' GROUP BY 1 ORDER BY 1;

SELECT s.identifier, b.classification::text, count(*) FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:va/%' GROUP BY 1,2 ORDER BY 1,2;
```
After the commit, `passage` per session must rise by exactly the action counts (986 / 125 / 1) and the two 2027 joint-resolution and one resolution bill-label changes must show in the second query. I did not measure these baselines on production (Mac replica reads only); your numbers win.
0c. **Gates** (all must hold before Part 1; say which fail):
* No other write: no recompute, load, scrape, archive, rebuild or restart for **any** state in flight; no ddp-sync job in the last 10 to 12 minutes; **pause any pending ddp-sync restart** (as you did on 11-24, `20261124-2244`).
* **Virginia has no run in flight** and none about to start: read Virginia's start from ddp-sync `main` (`sync_schedule.yaml`, `openstates_scrape.timing`); not within Sunday 02:00 UTC and not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00).
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. The silent window and the commit (a production step: only under a go naming this note)
This is the plan's silent window (`PLAN-state-specific-handling.md`, "Silent window"), because the commit moves `updated_at` on the bills whose action labels change, and the broker's bill-event check reads that.
1. **Before:** report whether a scheduled broker bill-event task (`check_openstates_bill_events`) exists on production now (your 11-16 note said none; check, do not assume); if it does, switch it off for the window. Rule out a signalled check for Virginia: no queued or running check, and `recheck_requested` false for Virginia's watermark row (if true with nothing queued, run one check for Virginia by hand first and let it finish).
2. **Commit** (all three sessions in one run, no `--session`, as in the dry run; it is all-or-nothing, so do not retry with another `--expect`):
`PYTHONPATH=<worktree> os-text-extract relabel va --commit --expect 1115 --list <lasting path>/va-relabel-commit-core1a9c2728-20261202.csv`
Expected: `va: [COMMITTED] actions changed=1112 ... | bills changed=3 ...`; `(none) -> passage: 1112`; the same bill lines; `latest_passage_date=2`. The list file is the audit record and the `--undo` path (never overwritten; it takes its name only after the commit). Paste the lines, the list's row count (1,115) and md5.
3. **Second dry run:** `relabel va --dry-run --list <new name>`: expect `actions changed=0`, `bills changed=0`.
4. **After:** if the bill-event task was off, clear Virginia's `bootstrapped_at` (its one `JurisdictionEventWatermark` row) so its next run is the silent first run, switch the task back on, and after its first run report that **0 bill events were published for Virginia** since step 1; then resume anything you paused.
5. **ddp-sync's copy of the 3 bills' type:** the relabel writes a bill-only label change without moving `updated_at`, so ddp-sync keeps the old type text for those bills until their next update (core's `relabel` docstring says so). The 3 bills are HJ 34, SJ 31 and one SR in 2027; **I ask for nothing here**; I list it so nobody reads the old text as a miss.

## Part 2. Checks after the commit (read-only, yours; paste the exact lines)
* The Part 0b queries again: `passage` per session up by exactly 986 / 125 / 1; 2027 bill labels show the three changes.
* `validate_bill_stages --jurisdictions va` on production (the tool's `--api-url` form if that is how you run it): the "Passed both chambers with no Passed one chamber" line for joint resolutions (OPEN-1080's 142, gate wants 0) must be **0**, and **no bill's stage moves backwards**. I expect it to be 0; I have not measured it on production.
* **The nightly chain against the counted votes.** Name the next scheduled job that touches Virginia's scorecard data after the commit (broker `backfill_eligible_for_scorecard va` and `validate_scorecards` are the broker's own pair; I do not know whether the broker re-reads labels by itself or only on its next backfill) and, **read-only**, paste its output after it runs: `validate_scorecards` clean (my 11-29 reference: 139,788 votes, mismatches all FL) and `reconcile_scorecards` mismatches. **Do not run a backfill from this note**; if none is scheduled, say so and stop; I will ask for it separately with the list.
* The counted-vote change Ramon approved (13 tracked bills, 21 bill-chambers, 40 of 146 legislators, at most about 4 points each) is **the expected result**, not a stop: I compare on the Mac side.

## Part 3. What I check on the Mac side (mine; no production access)
Re-read Virginia on the Mac replica after replication: passage counts per session; `validate_bill_stages --jurisdictions va` through the Mac api-v3; the broker's counted-vote list on the dev broker against Ramon's approved list (13 tracked bills, 21 bill-chambers) and a sample of ten of the 1,112 lines against the legislature's own history. I post findings on OPEN-1078 and OPEN-1080.

## Stop conditions (stop, write nothing more, report)
Any dry-run `changed` different from 1112 actions and 3 bills (do not edit `--expect` to fit); the worktree commit is not `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` or the rule lines are missing; a Virginia run in flight or starting inside the window; any ddp-sync job or restart landing; a bill-event published for Virginia during the window; the commit refuses ("changed since it was read; rolled back": report and do not retry); the second dry run not 0; the host unreachable.

## Rollback
Inside the window: `PYTHONPATH=<worktree> os-text-extract relabel va --undo <lasting path>/va-relabel-commit-core1a9c2728-20261202.csv --commit --list <lasting path>/va-relabel-undone-core1a9c2728-20261202.csv` (puts each listed item's old labels back if it still holds the new ones), then the same silent-window steps 4 and 5. **Only if Ramon asks.** The RDS restore point you recorded in Part 0c is the last resort and is Ramon's call.

## Not authorized
Any other state; any `--session` run, `all`, or another `--expect`; a recompute, a scrape, a load or a rescrape of Virginia; a broker backfill or any broker write; the manifest rollout; any rebuild, restart or image change; any core other than `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`; any full address, account number or ARN in a reply.

## What I did not verify
Production counts (everything above is from the Mac replica and your 12-02 dry run); the per-session and per-`kind` split of the list file (derived, not read); the counted-vote figures Ramon approved (13, 21, 40 of 146, about 4 points: relayed by the Project Manager, not re-measured today); State Specific Handling's 1,111 + 4 count; whether a bill-event task is scheduled on production today; whether the broker re-reads labels without a backfill.

Tickets: OPEN-1078, OPEN-1080, OPEN-545, OPEN-546, OPEN-615; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
