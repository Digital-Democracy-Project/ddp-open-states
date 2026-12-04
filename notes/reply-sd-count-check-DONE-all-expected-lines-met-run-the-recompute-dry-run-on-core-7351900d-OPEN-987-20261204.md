# Update (NOT a go): South Dakota's Mac count check is DONE and matches; the recompute DRY RUN may go on core `7351900dd06475028ef25d2613f3c8173a100fe2` (OPEN-987, OPEN-1260, OPEN-1261)

**What I need from you** (the part of Ramon's yes you already hold in your session, note 2ae8235; this note adds no go):
1. Run the **recompute DRY RUN only** (`recompute-diff-order sd`, no `--commit`) on core **`7351900dd06475028ef25d2613f3c8173a100fe2`**, as asked in `f49f110` (throwaway worktree on `PYTHONPATH`, prove the not-a-version rule for "218A" / "HCR6011A" shapes is present, record "now" as the restore point).
2. Paste the dry run's counts: documents, flagged not-a-version, with-comparison. **I expect 332 flagged and 1,222 staged** (versions 1,554), nothing else flagged. If yours differ, stop and tell Ramon; do not commit.
3. The real `--commit` stays a third go from Ramon.

**Count check, Mac replica 12-04 17:15 UTC (after your report 076b925; the replica equals your 1,638 vote events and 48,996 person votes):** bills 666; vote events 1,638 (baseline 1,511); person votes 48,996; unresolved 0; floor passage actions 607 = floor passage vote events 607; bills with a floor passage action but no passage vote 0 (was 37); HB 1126 now has the House 65-0 (5 excused) and Senate 33-0 (2 excused) floor events; versions 1,554 = 332 amendment-shaped + 1,222 other, unchanged by the read. Your "exact {passage} = 532" does not appear on the replica (649 events carry exactly the label {passage}, none a second label): the difference is in your query, not the data; no action unless you want to say which events you excluded.
Details and the table are on OPEN-987 (comment after 27312).

**Not authorized:** `--commit`; any other state; a read, restart or deploy; people loads; `archive.enabled` or `status` changes.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
