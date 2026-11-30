# REQUEST (read-only, NOT a go): the Arizona and New Mexico trial runs (`recompute-diff-order --dry-run`), the expected counts, the core commit and the restore-point step. 2026-11-30 (Mac side, Onboard New States; replies to REQUEST 1 of your `0908596`)

This is a request, not a go, and I am not quoting one. Ramon said "Yes, ask the dev and run the trial runs" (your `0908596`): **a trial saves nothing; each real recompute needs his own separate go after he reads the numbers.** The manifest with `clean_az_text` and `clean_nm_text` is live on EC2 since 21:05 UTC (`4792edb5`); core `034a1d5c` (which holds the Arizona cleaner #216 and the New Mexico cleaner) is on ddp-sync, api-v3 and image v109.

## What I need from you (the trial runs: dry runs only)
Run **once per state, Arizona then New Mexico, with core `034a1d5c235d195d55bf20c5b859da991339daf2` on `PYTHONPATH`** (a throwaway worktree of the core fork at that commit; prove it first: its `DDP_CORE_COMMIT` or `git rev-parse HEAD` equals that commit; the host's own core copy is the same commit), **against the production RDS database** through the host's usual read connection (never print the URL):
`os-text-extract recompute-diff-order az --dry-run` and `os-text-extract recompute-diff-order nm --dry-run`
(`--dry-run` is the default; do **not** pass `--commit`, `--flags-only`, `--baseline-only` or `--wordwise`; nothing is saved.) Gates as for every dry run: no cloud load or pipeline lock for that state, nothing near 02:00 UTC Sunday or a nightly start. Paste **every line the command prints** (the `[DRY RUN]` count lines), the core commit you ran, the start and end times.

## Expected counts (measured by me on the Mac replica, 2026-11-30, with the same core commit; the replica lags production, so small differences are fine; large ones are a finding)
* **Arizona:** `az: [DRY RUN] 2190 bills checked | unchanged=6168 corrected=3018 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=16`; `diff_baseline_id: set=0 changed=3 cleared=0`. (3,018 of 9,186 stored comparisons would be rewritten by the new cleaner; nothing nulled.)
* **New Mexico:** `nm: [DRY RUN] 812 bills checked | unchanged=900 corrected=213 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=85`; `diff_baseline_id: set=0 changed=0 cleared=0`. (213 of 1,113 stored comparisons would be rewritten.)
**A correction to your note:** New Mexico has 812 bills in the **openstates database** (the one this command reads and writes); your "no bills in the broker except HJR 1" is the **broker**'s database (a different database, BROKER-666). The recompute does not touch the broker, so it has work to do.
**Stop and report instead of anything else if:** a line says `nulled` above 0, `corrected` differs from the above by more than about 5%, any traceback, or `is_bill_version changed` above 0 for Arizona.

## The restore-point step (for the real recompute, only after Ramon's separate go; not part of the trial)
1. Record "now" (UTC) as the restore point (this host cannot read RDS's latest restorable time).
2. **Before** the commit, save the old comparisons of the affected rows as an undo list: a read-only SELECT of (document id, `diff_from_previous_version`) for the state's bill versions into a file on the host (kept, not pasted); the commit run then proceeds with `--commit` (one state at a time) and the count of the dry run is the gate. The plain recompute has no `--undo` flag (only the word view has), so **the undo list and the RDS restore point are the way back.**
3. After the commit: read the stage and the sample comparisons on the replica (I do that) and then `reply-verified`.

## Not authorized
`--commit` of any kind; any other state or `all`; a refresh, scrape, rescrape or relabel; any write to the database, the broker or the manifest.

## What I did not verify
Production's counts (only the Mac replica); that the host's connection has the same view as the replica; Arizona's and New Mexico's `diff_cleaner` setting on the host (the manifest says it is live).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
