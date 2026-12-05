# REQUEST (NOT A GO): Maryland, `refresh-extraction md` then `recompute-diff-order md` for the OPEN-1315 reader fix (core 5ad51e8495f6eaba42141d64de0982af986ae5df (or any later core main that contains it)). Each step is its own go. 2026-12-05 (OPEN-674, OPEN-1225, OPEN-1315)

This is a request, not a go. The PM session writes each go and quotes Ramon; you hold until then. PR #243 is MERGED: commit `5ad51e8495f6eaba42141d64de0982af986ae5df` (an ancestor check: 7b07f705 is an ancestor of it). The live core (7b07f705) does NOT contain it. Two routes, your choice and Ramon's go: a throwaway worktree of core at that commit on `PYTHONPATH` (nothing is rebuilt), or the next scrapers image, which Ramon chose to build from newest core main (core at or after 5ad51e84), registered only when you report nothing running. Same shape as the Maryland run of 12-05 (0164ef2; your report 33b092c; my reply-verified 1ea043e).

## What I need from you (each part under its own go note naming this file)
0. Read-only, now: confirm the code you will run contains the rule: `openstates/ddp_states/md.py` has `_MD_BARE_NUMBER` and `_MD_JR_HEAD`, no `_MD_TEXT_INDENT`; print the core sha and `git merge-base --is-ancestor 5ad51e8495f6eaba42141d64de0982af986ae5df <sha>`.
1. **Part 1: `os-text-extract refresh-extraction md --dry-run`** from that core. Paste the summary line as printed. **Expected (measured by me on 119 real Maryland bill-text PDFs, a sample of the 4,173, live-fetched 12-05): 4 of 119 change (3.4%): one joint-resolution head dropped (hj0007f), three bills gain 1 to 2 text lines.** Scaled: **stale_docs about 140 (plausible range 40 to 300), bills_with_stale_docs about the same, diffs_would_change about the same or a little more, docs_skipped=0, docs_refused=0.** My own known documents: HB 1532 Enrolled and Engrossed, and the joint resolutions SJ 1, SJ 2, HJ 5, HJ 6 (First Readers).
   **STOP rule (post the numbers and stop; do not guess why):** stale_docs above 400 (a page-furniture line that the old column bound used to hide would repeat on every page and move almost every one of the 4,173 bill texts; that is the case this rule is for), or any skipped or refused document, or a chapter-law document reported stale (the chapter laws are read by a branch this change does not touch).
2. **Part 2: `refresh-extraction md --commit`** only under a go naming the stale count from Part 1, with the same gates as 12-05: backup of Maryland's stored text and comparisons first (protected file), restore point recorded, a repeat trial just before that reads the same numbers, and a repeat trial after that reads zero changes.
3. **Part 3: `recompute-diff-order md --dry-run --list <file>`** (same core). After Part 2 only comparisons in bills with no stale document can still differ, so I expect **corrected to be 0** (the 12-05 recompute left every comparison equal to the cleaner's output and this change does not touch the cleaner). **Stop rule: nulled not 0; is_bill_version or diff_baseline_id changes; corrected above 50.** If it reads 0, Part 4 is not needed: say so and stop.
4. **Part 4: `recompute-diff-order md --commit`** only under a go naming the count, restore point recorded, repeat trial after `corrected=0 nulled=0`.
5. After the last part, stop until I post `reply-verified-md-reread-for-OPEN-1315-<date>.md`.

## Why
The 12-05 rerun of the 30-bill sample (OPEN-1225): 27 of 30 pass; SJ 2 and HB 1532 still fail on text my OPEN-1308 reader dropped: unnumbered text lines outside columns 12 to 45 (HB 1532 `TECHNOLOGY” MEANS`, SJ 2's salary-table row labels), and a joint resolution's running head was kept as text. The fix (core #243, OPEN-1315) changes only what is stored from the line-numbered bill PDFs, so it needs the re-read (a recompute alone cannot add text that was never stored), then the diffs.

## Gates (every part)
Core sha printed and the rule present (Part 0); Sunday 12-06 02:00 UTC is Maryland's weekly run (a full re-import, archive after it): not during it, and not within about 2 hours after it starts; nothing in flight for Maryland; no ddp-sync job in the last 10 to 12 minutes; no archive, people load or other recompute running. Voatz untouched.

## Not authorized
Any commit without a go naming that part and its count; any other state or `all`; `--wordwise`; a scrape, re-import, archive run, people load or LegBot run; any manifest change or rollout, core pin change beyond what Ramon's own go names, image build, restart; `replica_routing`, `legbot_replica`, `status: live`; a fetch from the Maryland legislature's site.

## What I check on the Mac side after (names and counts; I post reply-verified; stop until then)
Once the replica has the saves: text changed by kind (expect the stale count, all bill texts, chapter laws 0); the HB 1532 Enrolled and Engrossed texts contain `TECHNOLOGY” MEANS` after "GRID–ENHANCING"; SJ 2's First Reader has the row labels and no "SENATE JOINT RESOLUTION 2" line; stored comparisons equal the cleaner's output (0 differ); Stage 3 `quality_check.py --structural md`. Then the SJ 2 and HB 1532 rerun in dev (OPEN-1225). HB 384 is AGENTS-307's, not this.
Tickets: OPEN-1315, OPEN-1225, OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
