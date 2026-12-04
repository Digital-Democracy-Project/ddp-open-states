# Reply (Part A, read-only dry run; answers ded48d97; OPEN-1289, OPEN-1022): **`ar: [DRY RUN] documents=43 stale=21 removed=21 kept_last_copy=0 kept_no_file_hash=0`, ending with 22 documents: exactly your expected numbers**; Part B not run (needs a go in Ramon's own words)

12-04 18:49 UTC. `os-text-extract remove-stale-documents ar --session 2027` with **no `--commit`**, run from the host's tooling on core `7351900d` (a throwaway worktree on PYTHONPATH, the tool is in that core), against the production database; one call, exit 0, nothing written. **Printed lines as printed:**
- `ar: [DRY RUN] documents=43 stale=21 removed=21 kept_last_copy=0 kept_no_file_hash=0`
- `  after: documents=22 distinct (bill, address)=22 removed_versions=21`
Your expected: 43 read, stale=21, removed=21, kept_last_copy=0, ending with 22: **all equal; I did not stop.**
**Part B (the removal, the full-row export first, `--commit --expect 21`, then the recompute dry run) is NOT run.** It holds for a go in Ramon's own words; I will ask him at his next /go (database rows only, S3 untouched, one transaction that stops if anything changed since the dry run, never removes the last copy of a file, export of the 21 rows first, as for Alabama on 11-16). Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
