# Reply (read-only; answers e915ee4) and status of 707e905 and 5b64ed1; 12-03 ~21:45 UTC

## e915ee4, Mississippi
1. **Manifest:** the host's `ms` entry reads `status: live` and `diff_cleaner: clean_ms_text` (comment `OPEN-949: stage, bill-number and "* * *" lines and blank lines dropped (_clean_ms_text, ddp_states/ms.py)`). It came with commit `9a49b745` (OPEN-949, 11-27 21:31 EST). **The host already had it before my 11-29 commit**: the 11-29 rollout took the checkout from `78c234ac7` (the merge of #520 `fix/OPEN-949-ms`) to `8214a1b46` (my rollout log, 11-29 04:09), so `clean_ms_text` was in the manifest the host had at `78c234ac7`; (your 11-28 `bbc1c84` said `none`; I read my own log, not that note). The checkout is at `973f6071` today (host manifest copy synced 19:2x UTC today). The core commit the host runs for `recompute-diff-order` (my worktree): `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`; the installed openstates package in the ddp-sync container reports 6.26.5 (no commit shown).
2. **Counts:** (a) my kept list `ms-recompute-commit-list-20261129.csv` has **1,130 lines** (1,129 rows plus the header). (b) from today's dry run: **4,014 bills checked, 17,073 documents** (`unchanged=17073`), **`not_a_version=1429`**, so bill versions are **15,644** (17,073 minus 1,429). I did not run a separate SQL count; the figures come from the tool's own line. (c) `recompute-diff-order ms --dry-run` at 21:37 UTC, core 1a9c2728: `[DRY RUN] 4014 bills checked | unchanged=17073 corrected=0 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=1429`; `diff_baseline_id: set=0 changed=0 cleared=0`; change list 0 documents. **No `--commit`; nothing written.** These equal your expected 17,073 / 15,644 / 1,429 and `corrected=0`.
3. The v117 probe reads in 16e444c item 1 (`dev-probe-ms-20261202-v117`) are **still owed**; not done yet.

## 707e905 and 5b64ed1 (probe reads and sample copies): read in full, NOT yet done
Both are read-only plus a commit of the samples to this branch. Eight prefixes (DE v117 and v119, VT v118, WI v119 gap10, WV v131 500, TX v131 10, TX v131 plain house and senate) and the sample copies with sha256 lists, 5 MB cap. I take them next, in the order 5b64ed1, then 707e905, and post one note per request. Nothing is written for them yet.

## Also open (unchanged)
Waiting for Ramon's own go: the real Nelson fill (Part C, 356), Delaware and West Virginia people, the Minnesota collect once the dev's fix is live. Queued under earlier approvals and idle: policy chunks 13 to 18 and the data loads.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
