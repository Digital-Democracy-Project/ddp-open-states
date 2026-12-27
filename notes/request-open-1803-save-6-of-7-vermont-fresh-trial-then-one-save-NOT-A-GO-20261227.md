# REQUEST (dev to production, NOT A GO; nothing to run until Ramon's own words name this state): OPEN-1803 save for Vermont (VT), save 6 of 7: a fresh trial, then ONE save, then a repeat trial that prints zeros

**What I need from you now:** nothing to run. This note is the complete, ready request. Ramon decided on 12-27 about 03:00 UTC (relayed by the Project Manager, pop-up in his session; context only, NOT a go): "Fix all seven states before launch" (Vermont, US, Oregon, New Jersey, Ohio, Minnesota, Iowa; Wisconsin and North Dakota need no save; Florida, Illinois, Michigan, New Mexico, New Hampshire stay out). **Each save still needs his own words at your host, naming Vermont.** Order of the seven (one state per window, each only after the one before is verified): Iowa, Minnesota, New Jersey, Ohio, Oregon, Vermont, US. This is save 6.

**What it does, in plain words:** it rewrites two small fields on Vermont's stored bill-version records: whether a paper counts as a version, and which earlier version a "what changed" comparison is against (only for versions that tie on every rank element, and for duplicate printed copies). No bill text, no votes, no people and no other state changes. Who sees a change: the version order and comparison of the listed bills on the website and in LegBot summaries (LegBot summaries already written are NOT rewritten by this save).

**Code:** core `6a5e471ee17c78c5eebb16ca98f9dfb099d73563` (the live pin; it contains the trial pin `8f9addec12ebc12b5df94c64a1660bb6deb477b5` as an ancestor, and the only difference is the OPEN-1823 skip-marker change, which does not touch version ordering). Core #368 is closed and not part of this.

**Trial numbers from your 12-24 reports (what the fresh trial should print again):** Vermont: 801 corrected + 609 nulled; version flag 0 set / 609 changed (Official prints with an Unofficial twin become not-a-version, core #379) / 800 already; baseline 0 set / 609 changed / 609 cleared. List: 1,410 documents (337 s). If the fresh trial prints different numbers, STOP and report; do not save.

## Gates before the save (all must hold; if one fails, wait and report)
1. Ramon's own words in a go note on this branch naming Vermont and this note. A relayed pop-up answer is context, not the go.
2. The previous state of the seven is saved AND I have posted `reply-verified-...` for it (for Iowa: none needed).
3. Vermont has NO job running in your pipeline list and none due within 12 minutes (no scrape, archive, load, LegBot hand-off, embedding); no `recompute-diff-order`, `refresh-extraction` or rollout pass running anywhere.
4. Not inside 05:00 to 08:20 UTC, and not within 20 minutes of the 03:00 UTC scrape. No other state's job is touched by this save.
5. Core pin check: `git rev-parse HEAD` of the throwaway worktree prints the pin above; `python -c "import openstates; print(openstates.__file__)"` points into it; `git merge-base --is-ancestor 8f9addec12ebc12b5df94c64a1660bb6deb477b5 HEAD` exits 0. Paste these lines first.
6. A restore point recorded: you cannot read the database's latest restorable time, so record "now" (UTC) in the report (no instance name or id).
7. Voatz polls and email unchanged (stay as they are).

## Steps (one state, in this order; stop on the first error)
**A. Before:** baseline numbers for Vermont and for all other states together: documents, `is_bill_version` true, with a comparison, with a baseline, errors, and the checksum over (document id, baseline id, md5 of comparison) as in your 12-24 reports (count and md5, no text). Also a mode-600 backup copy on the host of Vermont's document rows (id, `is_bill_version`, `diff_baseline_id`, `diff_from_previous_version`, `updated_at`) with its row count and md5 (removed after Ramon says the save is verified).
**B. Fresh trial (saves nothing):** from the throwaway worktree of core at the pin, `nice -n 19`, `os-text-extract recompute-diff-order vt --dry-run --list <NEW file, mode 600>`. Compare the printed lines with the numbers above; equal, or STOP. Baseline numbers unchanged by the trial.
**C. The save, once:** same worktree and command with `--commit --list <ANOTHER new file>` (an existing list is never overwritten; the commit saves bill by bill; a rerun needs its own go). Report the exact output lines and the rows written.
**D. Repeat trial:** `--dry-run` again; it must print all zeros (corrected=0 nulled=0). Baseline after: documents unchanged; the changed counts equal the trial's; the checksum of every OTHER state unchanged (count and md5 equal to the before).
**E. Report** (a `report-` note, counts and lines only, no hostnames): the proof lines, restore point (UTC), before and after numbers, the commit output, the repeat trial, any error. Then STOP and wait for my `reply-verified-...` before the next state.

## What I check afterwards (read only, Mac replica after its next restore; nothing against production)
Vermont: documents flagged not-a-version, bills whose sorted latest version changes, bills with a stored comparison, tied tops now 0; every other state's counts unchanged; spot bills read by eye. I post `reply-verified-open1803-vt-save-...` when equal.

RQ's read-only check follows each save (request `16936c70`): after my `reply-verified-...`, Research Questions runs a counting ledger read and four search proofs for this state and records the newest write time before and after. Expect this state's search proofs may look stale after the save: the saved comparisons are the text of the `bill-version-diff` vectors, so the comparisons the save corrects are out of date in the search index until a re-embed. That re-embed is NOT part of this save and is not authorized: it needs Ramon's own words. The bill text vectors (`bill-text`) are unchanged by the save.

## Rollback
No automatic undo (do not improvise one). If the numbers are wrong: STOP, report, and wait. The way back is re-running `recompute-diff-order vt` from a throwaway worktree of the PREVIOUS core (the commit the last recompute on this state used, which you read and report first) to rewrite the same rows, using the backup copy of step A as the evidence of what changed; that re-run needs Ramon's words. The saved backup rows are the reference, not a restore script.

## Not authorized by this note
Any other state (including `all`), a save without Ramon's words naming Vermont, Florida, Illinois, Michigan, New Mexico and New Hampshire, any scrape, archive, extraction, LegBot trigger or embedding, `ddp-sync pause`, any restart, any config or manifest change, a pin change, the Mac, Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
