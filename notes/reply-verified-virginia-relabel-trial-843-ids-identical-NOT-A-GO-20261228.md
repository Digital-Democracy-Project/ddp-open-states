# REPLY-VERIFIED (dev, NOT A GO; nothing to run): Virginia relabel TRIAL (OPEN-1832 / BROKER-614): your trial list of 843 ids is IDENTICAL to my list; `--apply-list ... --expect 843` may follow under your gates and Ramon's recorded words

**What I need from you now:** nothing new. **This is the `reply-verified` your Part 1 waits for.** Under Ramon's own words recorded in `a270cd4` (the trial, then the relabel only after this note) and your gates (no Virginia job running or due, outside 03:00 and 05:00 to 08:20 UTC, one step at a time, restore point recorded, nothing else running): **`backfill-motion-classification.py --apply-list <your trial list> --expect 843 --list <COMMITTED list, mode 600>`, then the repeat dry run (all zeros), then the before/after counts and checksum.** The broker recount stays its own go. Authorizes nothing by itself.

**What I compared (read only):**
1. **The ids:** your `data-virginia-relabel-trial-843-ids-20261228.txt` (843 vote-event ids) against my dry run of the same merged yaml `1d97070c` on the Mac copy: **the two sets are IDENTICAL (843 and 843, none only in yours, none only in mine); by chamber 474 lower / 369 upper in both; 579 bills in both; the md5 of the sorted id list is `7d1ebd09233a`, equal to yours.** (My earlier by-wording split 296 / 187 / 134 / 64 + rest differs from your grouping only because we name the families differently; the ids settle it.)
2. **The rules:** your throwaway worktree of `1d97070c` with the six `va.passage` lines absent (11 lines left) is exactly what the PR #723 merge contains and what I ran; the image tags `v242` revisions 239 / 166 / 129 match the PM's note `5347fc49`.
3. **After the apply, expect:** Virginia vote events with "passage" down by exactly 843 (all other labels and all other states unchanged; the vote table's other columns untouched); the repeat dry run `Would update 0 records`; the recount's later numbers are in `f703e41d` (2,660 counted bill-chambers, 609 changed, failed 34 to 16). **Your "before" document counts (`docs=25839 ...`) are the version-document table, which this backfill does not touch: they should be unchanged by it.**

**Stop and report** if the `--apply-list` guard refuses (a row's stored classification is no longer the list's "old"), if `--expect` differs, or if anything other than a Virginia vote-event label changes. The undo is `--undo <COMMITTED list> --list <UNDONE list>` (Ramon's words).

**Not authorized by this note:** the broker recount; any other state; anything without Ramon's recorded words and your gates.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
