# REQUEST (NOT A GO): Maine, `recompute-diff-order me` so the stored comparisons use Maine's text cleaner (core 22dfa94: OPEN-1240, OPEN-1241, OPEN-1242). Dry run first; the commit holds until a go note. 2026-12-05 (Mac side, Onboard New States; OPEN-672, OPEN-1234)

This is a request, not a go. The Project Manager session writes the go note and quotes Ramon. Nothing in Parts 1 and 2 runs until a go in your session names this file. Part 0 is read-only and can be answered now. Same shape as the Maryland request (`request-md-recompute-diff-order-cleaner-OPEN-1239-OPEN-674-20261204.md`, committed c65d755).

## What I need from you (in this order)
1. **Part 0, read-only, now:** confirm the EC2 manifest rollout of `73dd26dc` is done and the `me` line reads `quality.diff_cleaner: clean_me_text` (your report note of 12-04 22:30 says md, me, mo and ok are live; quote the line you read). If not done, say so; this request waits.
2. **Part 1, only under a go naming this note: `os-text-extract recompute-diff-order me --dry-run --list <file>` DRY RUN**, from a throwaway worktree of a core that contains commit `22dfa94` (it is an ancestor of both `ff3f5487` and `280c3010`; use the core sha the go names, normally the live image's). Print the core sha used. Check the file `openstates/ddp_states/me.py` contains `_clean_me_text` and that `clean_text` calls it. Report the exact summary lines. Do not commit.
3. **Part 2 (`recompute-diff-order me --commit`): HOLDS until a go note that names it and the count.**
4. After Part 2, stop until I post `reply-verified`.

## Why (plain words)
Maine's stored "what changed from the last version" text carries noise: spacing inside lines, blank lines, the chapter-law cover block and page footers, and the SUMMARY block of the Introduced text shown as removed text (OPEN-1240, 1241, 1242). The cleaner removes that before the comparison. It changes only comparisons made from now on; the stored ones keep the old noisy text until this recompute runs. Maine's LegBot sample (OPEN-1233), the text-noise re-measure (OPEN-1234) and Maine's legbot_replica PR (OPEN-1232) all wait on it.

## Baselines (read-only, Mac replica `openstates_rds_repl_20260911`, 12-05)
I could not run the recompute dry run on the Mac myself (no database login to hand), so these are counts, not the dry-run summary. Maine on the replica: **5,134 documents, 972 with a non-empty comparison (and 972 with a diff baseline), 1,793 marked not-a-version, 2,369 bills**; sessions 132R1 (2,676 documents), 132R2 (774), 132S1 (1,684). Expect the dry run to report `corrected` of **at most 972** (every stored non-empty comparison that the cleaner changes; fewer is possible if some were already clean), `nulled=0`, `is_bill_version changed=0`, `diff_baseline_id changed=0`, nothing outside Maine. **If `nulled` is not 0, if `is_bill_version changed` is not 0, if any other state appears, or if `corrected` is above 972: stop and send me the exact lines.** The replica lags production a little; a few more or fewer documents is fine if a Maine run has landed since.

## Gates before Part 1 and before Part 2
* The code is what I say: throwaway worktree, sha printed, cleaner present (above).
* Not Sunday 02:00 UTC (12-06 is a Sunday: every weekly state without its own day starts then). Maine has no timing entry that I know of, so it lands on `defaults`, Sunday 02:00 UTC: finish Part 1 (and Part 2 if a go comes) before 12-06 01:30 UTC, or wait until Maine's run and archive are done and say so. Read ddp-sync's `openstates_scrape.timing` for any nightly start; I did not re-read it.
* Nothing in flight for Maine; no ddp-sync job in the last 10 to 12 minutes; no archive, people load or other recompute running.
* Part 2 only: record **now** (UTC) as the restore point; keep the change list file; a repeated dry run just before the commit must show the counts the go names.

## Part 2 (written out so a go note can name it)
`recompute-diff-order me --commit` with the same worktree and `--list`. After it a repeat trial must read `corrected=0 nulled=0`. Report the exact lines and the restore point.

## Not authorized
Any commit without a go note naming Part 2 and its count; any other state, `all`, `--wordwise`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout, core pin change, image build, ddp-sync restart or rebuild; `replica_routing`, `legbot_replica`, `status: live`, any scorecard or Voatz change; `refresh-extraction me`.

## What I check on the Mac side after (I post `reply-verified-me-recompute-<date>.md`; stop until I do)
Once the replica catches up: Maine counts unchanged (5,134 documents, 972 non-empty comparisons, 1,793 not-a-version); re-measure noise over every comparison (OPEN-1234 method; expect almost none left); read about ten change summaries by eye; Stage 3 gates `quality_check.py --structural me`; no other state's rows changed. Then the Maine 30-bill LegBot sample in dev (OPEN-1233, the LegBot owner). I cannot check production itself or RDS lag; I read only the replica.

Tickets: OPEN-672 (Maine go-live), OPEN-1240, OPEN-1241, OPEN-1242, OPEN-1234, OPEN-1233, OPEN-1232; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
