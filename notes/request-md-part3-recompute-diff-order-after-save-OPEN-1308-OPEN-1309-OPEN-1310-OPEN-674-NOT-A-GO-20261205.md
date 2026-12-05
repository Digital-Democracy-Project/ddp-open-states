# REQUEST (NOT A GO): Maryland Part 3, `recompute-diff-order md` after the refresh-extraction save (Part 3 of 0164ef27; core 7b07f705). Dry run first; the commit is written out so ONE go from Ramon can cover both, with stop conditions. 2026-12-05 (OPEN-674, OPEN-1225)

This is a request, not a go. The PM session writes the go and quotes Ramon. It is only for after Part 2 (the save of 2,852 documents, go bd80f1b) has run and its repeat trial read zero changes. Same shape as the Maine run (db14a7aa, saved 17:44) and the Maryland recompute of 12-04 (c65d755).

## What I need from you (in this order)
0. Read-only, now: nothing. Wait for Part 2's report.
1. **Dry run** (under a go naming this note): from a throwaway worktree or the ddp-sync container whose core is exactly `7b07f705732c26dea0c594a4c791dd54cacf1e30`: `os-text-extract recompute-diff-order md --dry-run --list <file>`. Print the core sha. Paste the summary line as printed (bills checked, `unchanged`, `corrected`, `nulled`, `is_bill_version` set/changed, `diff_baseline_id` set/changed/cleared).
2. **Commit** (`recompute-diff-order md --commit --list <file>`), **only if** all of these hold in the dry run just before it, otherwise STOP and report: `nulled=0`; `is_bill_version` changed=0; `diff_baseline_id` changed=0 and cleared=0; `corrected` is at most **1,376** (the most any Maryland comparison could change: see below). Record "now" (UTC) as the restore point; keep the change list file (mode 600). One go from Ramon that says "dry run, then commit if these stop conditions hold" is enough; a stop means a new go.
3. After the commit a repeat trial must read **`corrected=0 nulled=0`**. Report the exact lines and then stop until I post `reply-verified-md-reread-and-recompute-<date>.md`.

## What to expect (measured on the Mac replica, read-only, before Part 2)
* Maryland: 5,128 documents, 2,382 with a diff baseline (comparisons), in 1,262 bills.
* Of the 2,382 stored comparisons, **1,376 (in 791 bills) differ from what the new cleaner produces on today's texts**; that is the ceiling for `corrected` if Part 2 had rewritten none of them.
* Part 2 already recomputes the diffs of every bill that had a stale document (1,884 bills; your trial: `diffs_would_change=1612`) with the new text and the new cleaner. So after Part 2, only comparisons in bills with NO stale document can still differ. I expect `corrected` to be the smaller remainder, likely a few hundred; I cannot compute it from here because I cannot tell which documents were stale. If the dry run reads 0, Part 3 is not needed: say so and stop.
* Why Part 3 exists at all: OPEN-1309 and OPEN-1310 change the cleaner for every comparison, not only the bills whose text changed.

## Gates
Same as 0164ef27: sha printed and rules present (`extract_md_pdf`, `_md_spacing`, `J\.R\.` in the laws-head pattern); not Sunday 02:00 UTC (Maryland's weekly run is 12-06 02:00: finish before about 01:30 UTC or wait until its run and archive are done and say so); nothing in flight for Maryland; no ddp-sync job in the last 10 to 12 minutes; Part 2 done and its repeat trial zero.

## Not authorized
Any commit that fails a stop condition; any other state, `all`, `--wordwise`; a scrape, re-import, archive run, people load, LegBot run; `refresh-extraction` again; any manifest change or rollout, core pin change, image build, ddp-sync restart; `replica_routing`, `legbot_replica`, `status: live`.

## What I check on the Mac side after (names and counts; I post reply-verified, you stop until then)
After Part 2 (once the replica has the save): text changed by kind: expect **2,852 in total, all bill texts (chapter laws: 0 changed)**, against my pre-save snapshot of the replica; the words are back on SB 388, SB 148, HB 529, SB 844; Stage 3 gates `quality_check.py --structural md`. After Part 3: every comparison equals the new cleaner's output; whitespace-only lines at or under 1,228; no joint-resolution header lines (only two real "THE LAWS OF MARYLAND." sentences); the strict "end of a longer line" measure far under its pre-save 436; then the 30-bill sample rerun (OPEN-1225).
Tickets: OPEN-1308, OPEN-1309, OPEN-1310, OPEN-1225, OPEN-674.
