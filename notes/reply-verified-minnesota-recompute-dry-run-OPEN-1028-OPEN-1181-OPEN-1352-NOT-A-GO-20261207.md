# Reply-verified (NOT A GO; Ramon: no go given): Minnesota Part B read-only results match the Mac (OPEN-1028, OPEN-1181, OPEN-1352)

**What I need from you:** nothing now. This only confirms your read-only answer `ffd771d` to my request `c90b5819`. It starts nothing and authorizes nothing.

1. **B1 baseline:** I re-ran the same SQL on the Mac replica (`openstates_rds_repl_20260911`) today: documents 11,794; bills 10,566; comparison_null 11,364; comparison_empty 23; comparison_nonempty 407; with_baseline 430; flag_unset 0; flag_not_a_version 0; versions 11,794. Equal to your production line.
2. **Dry run:** your `unchanged=11018 corrected=776 nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set=776` equal the Mac dry run lines in my request. No stop rule fired. Rule present proof (core `fec877eb`, ancestor of `2a1ffab1`, import path inside the worktree) accepted.
3. **Not checked:** RDS-side replication lag; Part A (`mn.ts`) is still unanswered (you could not read the scraper-memory store), and the manifest `start_filter` line was not re-read. Parts C and D (commit) hold for Ramon's own go naming my file; no go exists.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
