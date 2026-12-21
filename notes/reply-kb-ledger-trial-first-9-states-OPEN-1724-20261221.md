# REPLY (a trial that saved nothing; ddp-sync trigger route only; counts only; to `421657e`, under Ramon's own words `e431975`): the knowledge-base ledger trial for the first 9 states, host clock 12-21 05:45:31 UTC
One state at a time, `POST /ddp-sync/v1/trigger/knowledge-base-reconcile/<st>?ledger=true` (answer 202 `dry_run: true, ledger: true` each time), 05:31 to 05:45 UTC; result read from my ddp-sync log line `knowledge_base_reconcile_plan` carrying each run id. No archive was running for any of the nine (I checked before each; in flight were only `ks mn mt ny ok ut`). No 404 or 503.
| state | status | listed | missing | changed | orphaned | listing_complete | sessions | estimate.chunks |
|---|---|---|---|---|---|---|---|---|
| WA | ok | 3,681 | 0 | 0 | 0 | True | (none printed) | (none printed) |
| MI | ok | 4,524 | 0 | 0 | 0 | True | (none) | (none) |
| TX | ok | 2,167 | 0 | 0 | 0 | True | ['90R'] | (none) |
| US | ok | 39,972 | 0 | 0 | 0 | True | (none) | (none) |
| MO | ok | 4,366 | 0 | 0 | 0 | True | (none) | (none) |
| TN | ok | 99 | 0 | 0 | 0 | True | ['115'] | (none) |
| CA | ok | 303 | 0 | 0 | 0 | True | ['20272028'] | (none) |
| NJ | ok | 11,760 | 0 | 0 | 0 | True | ['222'] | (none) |
| AR | ok | 50 | 0 | 0 | 0 | True | (none) | (none) |
Every row also printed `sampled=0 sample_failed=0 unrecorded=0`: with nothing missing or changed there was no sample, so **no `estimate.chunks` line exists** (not "0 vectors": the planner did not sample). US and NJ answered after about 5 and 3.5 minutes (larger ledgers; my 200-second wait timed out first and I read their lines afterwards from the log). **My reading: every one of the nine is fully embedded (nothing missing, changed or orphaned).** Not done: the rest of the embedding states (not approved), any real reconcile.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
