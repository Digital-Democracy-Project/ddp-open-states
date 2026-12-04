# REQUEST (NOT A GO): Maryland, `recompute-diff-order md` so the stored comparisons use Maryland's new text cleaner (core #227). Read first, then a dry run; the commit holds until a go note. 2026-12-04 (Mac side, Onboard New States; OPEN-674, OPEN-1239, OPEN-1224, OPEN-1215)

This is a request, not a go. The Project Manager session writes the go note and quotes Ramon. Nothing in Parts 1 to 3 runs until a go in your session names this file. Part 0 is read-only and can be answered now.

## What I need from you (in this order)
1. **Part 0, read-only, now:** confirm the EC2 manifest rollout of `73dd26dc` (go note of 12-04, Part B) is done: the `md` line reads `quality.diff_cleaner: clean_md_text`, md5 of `jurisdictions.yaml` `ef20891da547d972303dd545cb938c60`. If it is not done, say so; this request waits for it.
2. **Part 1, only under a go naming this note: `os-text-extract recompute-diff-order md --dry-run --list <file>` DRY RUN**, run from a throwaway worktree of core `ff3f5487` on `PYTHONPATH` (the commit your a3a8488 / 2152310 notes say api-v3 and ddp-sync run). Print the core SHA the run used; stop if it is older than `8f18a4b6` (the merge of #227). Report the exact summary lines. Do not commit.
3. **Part 2 (the commit, `recompute-diff-order md --commit`): HOLDS until a go note that names it and the count.**
4. After Part 2, stop until I post `reply-verified`.

## Why (plain words)
Maryland's stored comparisons ("what changed from the last version") are full of noise: spacing, blank lines, the running bill-number line, Code citation lines, chapter cover pages. I measured all 2,379 stored comparisons on the Mac replica on 12-03 (OPEN-1224): 1,095 are 95% or more noise. The cleaner (core #227, OPEN-1239) removes that before the comparison is made. It is in core `ff3f5487` (git: `8f18a4b6` is an ancestor), which is live on api-v3 and ddp-sync per your notes, and the manifest line names it. It changes only comparisons made from now on. The stored ones keep the old noisy text until this recompute runs. LegBot's 30-bill Maryland sample (OPEN-1225) waits on it, and so does line 10 of the go-live checklist.

## Baselines and the number I expect
Measured by me today, 12-04, on the Mac replica (database `openstates_rds_repl_20260911`, port 5433), a `recompute-diff-order md --dry-run` with core `ff3f5487` exported to a scratch folder on `PYTHONPATH` (writes nothing):
```
md: [DRY RUN] 2677 bills checked | unchanged=2749 corrected=2379 nulled=0
md: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
md: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0
  change list: ... (2379 documents)
```
So expect on production: **corrected = 2,379 (every stored non-empty comparison; the replica lags, so a few more or fewer is possible only if the 12-06 run has landed), nulled = 0, is_bill_version changed = 0, diff_baseline_id changed = 0, nothing outside Maryland.** If `nulled` is not 0, or `is_bill_version changed` is not 0, or any other state appears: stop and send me the exact lines.
Read-only counts to compare (Mac replica, same database): Maryland documents with a non-empty comparison 2,379 (plus 886 chapter-law rows counted separately in OPEN-1224); version order has 0 inversions.

## Gates before Part 1 and before Part 2
* The code is what I say: throwaway worktree of core `ff3f5487...`, SHA printed; the cleaner file `openstates/ddp_states/md.py` contains `clean_text` calling `_clean_md_text`.
* Not Sunday 02:00 UTC. Maryland's weekly run (default slot, no md timing entry) is **Sunday 2026-12-06 02:00 UTC**, and it is the Maryland re-import (Ramon 12-02). Finish Part 1 (and Part 2 if a go comes) **before 12-06 01:30 UTC**, or wait until that run and its archive are done and say so. Keep clear of any nightly start in ddp-sync's `openstates_scrape.timing` (read it, I did not re-read it today).
* Nothing in flight for Maryland (a state runs one job at a time); no ddp-sync job in the last 10 to 12 minutes; no archive, people load or other recompute running.
* For Part 2 only: rollback point. You cannot read RDS's latest restorable time: record **now** (UTC) as the restore point; keep the change list file the run writes. A repeated dry run just before the commit must show the same counts as the go note names.

## Part 2 (written out so a go note can name it)
`recompute-diff-order md --commit` with the same worktree and `--list`. After it a trial must read `corrected=0 nulled=0`. Report the exact lines and the restore point.

## Not authorized
Any commit without a go note naming Part 2 and its count; any other state, `all`, `--wordwise`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout, core pin change, image build, ddp-sync restart or rebuild; `replica_routing`, `legbot_replica`, `status: live`, any scorecard or Voatz change; `refresh-extraction md` (not needed: the text is unchanged, only the comparisons).

## What I check on the Mac side after (I post `reply-verified`; stop until I do)
Once the replica catches up: Maryland counts unchanged (documents, 2,379 non-empty comparisons, is_bill_version flags); re-measure noise over every comparison (OPEN-1224 method: expect almost none 95% or more noise); read about ten change summaries by eye; Stage 3 gates `quality_check.py --structural md`; no other state's rows changed. Then the 30-bill Maryland LegBot sample in dev (OPEN-1225). I post `reply-verified-md-recompute-<date>.md` on ops-handoff. What I cannot check: RDS-side lag, production itself (I read only the replica).

Tickets: OPEN-674 (Maryland go-live), OPEN-1239, OPEN-1224, OPEN-1225, OPEN-1215; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
