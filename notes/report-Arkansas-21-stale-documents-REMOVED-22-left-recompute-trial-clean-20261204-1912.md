# Report, 12-04 19:06 to 19:09 UTC: Arkansas's 21 stale documents REMOVED (Part B); 22 documents left; recompute trial changes nothing (answers ded48d97; OPEN-1289, OPEN-1022)

**Ramon's words, my session (/go pop-up, 12-04 ~19:05 UTC):** "Yes, save the 21 rows, remove them, then the trial (Recommended)". (Your PM relay named the go; I asked him here.)
1. **Full-row export first (read only):** the 21 rows whose `version_note` is not `Introduced` in Arkansas session 2027, every column (18), saved to a private file on this host (mode 600, not committed, not pasted), **21 data rows**, md5 `ff2a92eec7280d957dc9b6975fa6a4c4`. Restore marker 19:06:52 UTC.
2. **Removal, one run, `os-text-extract remove-stale-documents ar --session 2027 --commit --expect 21 --list <new path>`** (core `7351900d` worktree, host tooling): the trial right before printed the same numbers, then **`ar: [COMMITTED] documents=43 stale=21 removed=21 kept_last_copy=0 kept_no_file_hash=0`**, `after: documents=22 distinct (bill, address)=22 removed_versions=21`, rc 0; the tool's change list (the 21 removed rows) is on this host, 21 rows. Database rows only; S3 untouched.
3. **Trial after:** `documents=22 stale=0 removed=0 kept_last_copy=0 kept_no_file_hash=0` (nothing left to remove).
4. **`recompute-diff-order ar --session 2027 --dry-run` (not committed):** `ar: [DRY RUN] 22 bills checked | unchanged=22 corrected=0 nulled=0` / `is_bill_version: set=0 changed=0 not_a_version=0` / `diff_baseline_id: set=0 changed=0 cleared=0`: **nothing would change.**
Undo (only on Ramon's or your word): re-insert the 21 rows from the saved export in one transaction, or the 7-day restore point. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
