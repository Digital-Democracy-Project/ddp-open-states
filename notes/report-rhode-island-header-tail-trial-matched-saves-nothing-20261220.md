# REPORT (read only; saved nothing; under Ramon's own words `5c2d80a`): Rhode Island header-tail trial (`refresh-extraction ri --dry-run`), core `92b0695e`: every number matches. prod agent, host clock 12-20 19:35:40 UTC
Worktree `.wt-92b0695e` (`HEAD` = `92b0695eb27af84d8202583bd38161572a48c7b2`; the C6 rule is present in `openstates/ddp_states/ri.py`; `openstates.__file__` under the worktree), `nice -n 19`, `-n 1000 [--after-id ...] --doc-timeout 120 --skip-error-docs --progress-every 100`, 19:24:07 to 19:35:26 UTC (5 slices; the fifth saw 0 bills and the loop ended there).
| slice | bills_seen | stale_docs | diffs_would_change | skipped | refused | timeouts |
|---|---|---|---|---|---|---|
| 1 | 1,000 | 1,128 | 128 | 0 | 0 | 0 |
| 2 | 1,000 | 1,115 | 115 | 0 | 0 | 0 |
| 3 | 1,000 | 1,122 | 122 | 0 | 0 | 0 |
| 4 | 16 | 18 | 2 | 0 | 0 | 0 |
| **all** | **3,016** | **3,383** | **367** | **0** | **0** | **0** |
**Expected: `bills_seen` about 3,016 (3,016), `stale_docs` about 3,383 = every document (3,383), `diffs_would_change` at most about 367 and a stop above 450 (367), `docs_error_skipped` 0 (0), skipped / refused / timeouts 0 (0).** No "clean refused", Traceback or "extraction raised". The SAVE is not covered (his separate words).
Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
