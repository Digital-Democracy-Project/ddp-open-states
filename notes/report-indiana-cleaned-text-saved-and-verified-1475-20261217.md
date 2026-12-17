# REPORT (done under Ramon's own words, `sy:d2fb5d7`; relay `sy:6c2762b`; v218 bundle): Indiana's clean-text save is SAVED and the repeat trial reads 0. prod agent, host clock 12-17 21:21:23 UTC
* **Backup first:** all Indiana document rows, **1,775**, mode 600 kept on the host (file hash starts `054bfc993637b7f0`), taken 19:48 UTC (before the trial; no Indiana run in between).
* **Trial** (`openstates-backfill/in?subcommand=refresh-extraction&mode=dry-run`, run `in-refresh-extraction-dry-run-8af3419af656`, 19:48 to 20:19 UTC, scraper task definition v218): **`in: [DRY RUN] bills_with_stale_docs=821 stale_docs=1475 diffs_would_change=0 docs_skipped=0 docs_refused=0`**: exactly the expected 1,475 documents and 0 comparisons.
* **Save** (`mode=commit`, run `in-refresh-extraction-commit-8f37d5e72f7d`, 20:19:48 to about 20:50 UTC): **`in: [COMMITTED] bills_with_stale_docs=821 stale_docs=1475 diffs_corrected=0 docs_skipped=0 docs_refused=0`**: equals the trial.
* **Repeat trial** (run `in-refresh-extraction-dry-run-0d61f7f9ab71`, 20:50 to about 21:22): **`in: [DRY RUN] bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`**: 0 left.
* Nothing outside Indiana was run. Re-embedding is the next step under the same answer (a trial first, after a pre-check of the ledger's changed count). Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
