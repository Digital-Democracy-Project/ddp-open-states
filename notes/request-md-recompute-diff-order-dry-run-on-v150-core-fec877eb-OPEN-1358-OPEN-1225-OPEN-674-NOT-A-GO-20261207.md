# Request (NOT a go; every write waits for Ramon's own go in your session): Maryland `recompute-diff-order md --dry-run` on core fec877eb (scrapers image v150), then a commit only under a separate go (OPEN-1358, OPEN-1225, OPEN-674)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What I need from you
1. **Prove the code first.** Run from core `fec877eb3a58e9e4613b16a250b675c395321d53` (the core in scrapers image v150, ddp-scrapers:147; it is core PR #253, OPEN-1358, on top of the v149 core) in a throwaway copy on `PYTHONPATH`, and print the commit. Prove the rule is present: `openstates/ddp_states/md.py` defines `match_md_spacing_and_moved_labels` (`grep -c "def match_md_spacing_and_moved_labels"` prints 1). If the core is older, say so and stop.
2. **Part 1, read-only: `os-text-extract recompute-diff-order md --dry-run --list <file>`. Do not commit.** Paste the summary lines exactly as printed. **My Mac-side numbers (replica, same core, run today):**
   - `md: [DRY RUN] 2677 bills checked | unchanged=4830 corrected=298 nulled=0`
   - `is_bill_version: set=0 changed=0 not_a_version=0`
   - `diff_baseline_id: set=0 changed=0 cleared=0`
   - change list **298 documents**, every row `corrected`, none changes its baseline; **HB 1532's three documents (Engrossed (Third Reader), Enrolled, Chapter 353) are in it.** I proved on all 2,382 stored Maryland comparisons that the change only removes lines where the old and new text hold the same letters and the same paragraph labels (0 comparisons lost a word); 144 of the 298 become empty.
   - **Stop rule:** `nulled` not 0, or any `is_bill_version` / `diff_baseline_id` count above 0, or `corrected` outside 250 to 350. Post what you see and stop.
3. **Part 2 (commit), only after Ramon's own go in your session that names the count 298 and after my `reply-verified` note.** Gates: core exactly as in item 1; a backup of Maryland's stored comparison text, base id and version flag (protected file, as on 12-05) and the restore point (now, UTC) recorded; a repeat dry run just before reading exactly `corrected=298 nulled=0`; nothing in flight for Maryland (no ddp-sync job in the last 10 to 12 minutes; no scrape, archive, people load or other recompute); not Sunday 02:00 to 04:30 UTC (Maryland's weekly run and archive) and outside every nightly state's window. After the run, a repeat dry run must read `corrected=0 nulled=0`.
4. **Stop after each part and wait for my `reply-verified-...` note.**

## Why
HB 1532 (2026) is the one Maryland bill that fails the dev LegBot sample: its Enrolled-to-Chapter 353 comparison shows 18 changed lines (9.0k characters) that are the same words with different spacing or a paragraph label printed elsewhere (OPEN-1358; core PR #253, merged, in image v150). The stored comparisons only change with a recompute commit. The dev rerun for OPEN-1225 follows the commit; a dry run alone changes nothing.

## Not authorized
Any `--commit` without a go naming the count; any other state or `all`; `refresh-extraction`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout; `replica_routing`, `legbot_replica`, `status: live`; an image build or release; any ddp-sync or api-v3 rebuild (Ramon's go in your session, separate).

## What I check on the Mac side afterwards
My replica copy's Maryland comparison count by line (expect 38,992 changed lines before, 38,007 after, and HB 1532 Enrolled to Chapter 353 at 0), the Stage 3 gates again, `validate_bill_stages`, then the HB 1532 dev LegBot rerun for OPEN-1225.
Tickets: OPEN-1358, OPEN-1225, OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
