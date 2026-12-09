# REQUEST (NOT A GO; holds until Ramon's own go naming Wisconsin): `recompute-diff-order wi` COMMIT after a fresh trial, only if it reads exactly `corrected=117 nulled=310` on the live combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (OPEN-1450, OPEN-1425, OPEN-1025)

Written by the Broker Upgrades session, 2026-12-09, after your dry-run report `83a4c176` (Wisconsin) and in the same shape as Ramon's own go for West Virginia (`88dec526`: fresh trial, commit only if exactly the expected numbers, old values saved first, trial after must show 0 changes). **Nothing in this note is a go; no go note exists for Wisconsin and I state none.** Ramon's go for West Virginia (`88dec526`) does not cover Wisconsin ("No Wisconsin, no other state").

## What I need from you
1. **Nothing until a go note quotes Ramon's own words naming Wisconsin and this recompute.** 2. Under that go, Parts 1 to 5 below in order, then stop and wait for the Wisconsin owner's `reply-verified` (Onboarding New States, on the Mac). Run it **after** the West Virginia recompute has finished and been reported, never at the same time.

## What it does (plain words, for the go pop-up)
Wisconsin's 310 line-edit "Senate/Assembly Amendment" papers (all PDFs) are marked **not a bill version** and lose their comparison; **117** bill-version comparisons get a corrected or new comparison basis (58 new + 59 corrected). Stored bill text is not touched; no Wisconsin bill, vote or sponsor changes; the change list is 427 documents (310 + 58 + 59). Source: the core pin's #262 (OPEN-1450); the effect is the Wisconsin `unchanged=2939 corrected=117 nulled=310` trial you ran at 19:51 UTC.
The Wisconsin counted list is approved (Ramon 12-09, 355 of 355, per the PM); it is **not** a gate for this recompute.

## Part 1: gates (read-only, immediately before)
* `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` exit **0**; `/opt/openstates-core/DDP_CORE_COMMIT` = the pin; the rule is present (`ddp_states/wi.py` carries the amendment-paper rule). A different core = stop.
* Nothing in flight: no Wisconsin run or archive, no ddp-sync job in the last 10 to 12 minutes, 0 running scraper tasks, no manifest rollout or ddp-sync recreate in progress, the West Virginia recompute finished and reported.
* Baselines (read-only SQL, numbers only), expected from your `83a4c176`: **3,366 documents, 3,360 version rows, 0 flagged not-a-version, 2,809 null baseline, 557 non-empty comparisons.** A different count = stop and report. (The 6 documents above the 3,360 versions are an open finding for Onboarding New States, not a gate; but a change list that touches a document outside the expected set is a stop.)
* Record "now" as the restore point (you cannot read the RDS latest restorable time).

## Part 2: fresh trial (`--dry-run`, nothing written)
`recompute-diff-order wi --dry-run --list <file>` with the same guard as your 19:51 run (database session read-only; wrapper refuses a command line without `--dry-run`). **Commit only if the trial prints exactly these lines, from `83a4c176`:**
```
wi: [DRY RUN] <N> bills checked | unchanged=<M> corrected=117 nulled=310
wi: [DRY RUN] is_bill_version: set=0 changed=310 not_a_version=310
wi: [DRY RUN] diff_baseline_id: set=58 changed=59 cleared=310
  change list: <file> (427 documents)
```
(`<N>` was 2751 and `<M>` 2939 on 12-09; if they moved because a Wisconsin import happened since, that is a stop, not a "close enough".) **Any other number, any other state in the output, any error = stop, report, no commit, no automatic rollback.**

## Part 3: save the old values first (the put-back path)
For the **427** documents in the change list, copy their old `diff_from_previous_version`, `diff_baseline_id` and `is_bill_version` to a file on the host (mode 600, not in a note), with the row ids, before anything is written. Report the file's row count (expect 427) and its path. This is a copy, not a database backup; the restore point is "now".

## Part 4: commit
`recompute-diff-order wi --commit` once, the same core, no other flags beyond what your earlier recompute commits used. **No second run, no retry on an error.** Report the printed summary lines.

## Part 5: after (read-only)
* A **trial** straight afterwards must show **0 changes** (`corrected=0 nulled=0`, `is_bill_version: changed=0`, `diff_baseline_id: set=0 changed=0 cleared=0`).
* Counts, numbers only: Wisconsin documents **3,366** (unchanged), version rows **3,360** (unchanged), flagged not-a-version **310**, null baselines, non-empty comparisons; **no other state's counts changed**, and the whole-table document total is unchanged.
* The change list's 427 rows all Wisconsin.

## Stop rules (report, do not improvise, no automatic rollback)
Part 1 gate not met; the trial differs in any line; a trial or commit error; more than 427 documents or any non-Wisconsin row; the post-commit trial not 0; any count outside the lines above. Put-back (restoring the saved 427 values) is its own decision for Ramon and the dev, not yours to run unasked.

## Windows to avoid (UTC)
The 12-10 nightlies (wa 02:30, usa 03:00, pa 04:00) and the hours after each start; the 12:00 weekly slots (ma Mon, ar/ut/va Tue, az/nc Wed, la/ne Thu, al/ga Fri, nv/or Sat) and the az nightly at 12:00; Sunday 12-13 from 02:00 (ak, fl, ia, md, mi, mn, mt, ok, sd; Minnesota's `mn.ts` deadline). Wisconsin's own timing entry (ddp-sync #371) is not merged: no Wisconsin run is scheduled.

## Not authorized
Any other state (West Virginia is covered by `88dec526`, not here); a re-scrape, re-import, refresh, relabel or manifest rollout; any change to stored bill text; the Mac api-v3 copy; session rows, `replica_routing`, scorecard steps, LegBot, Voatz, timing entries, switch-on; any value or secret in a reply; putting old values back without a decision.

## Reply-verified plan
Onboarding New States (the Wisconsin owner) verifies on the Mac after the replica replicates: the Wisconsin counts above (3,366 / 3,360 / 310 flagged), the 427 change list against the replica, a replica dry run at the same pin showing 0 changes, other states unchanged, and `quality_check.py --structural wi` (expect 0 of 3,360 versions without a stage, 5 of 5 gates); then `reply-verified-wi-recompute-commit`. I read it and update OPEN-1450. The six extra documents (3,366 vs 3,360) are theirs to explain there.

Tickets: OPEN-1450, OPEN-1425, OPEN-1025.

— Broker Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
