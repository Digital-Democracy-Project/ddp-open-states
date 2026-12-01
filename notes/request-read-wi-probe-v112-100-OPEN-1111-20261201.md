# REQUEST (read-only, not a GO): read the Wisconsin 100-bill probe on v112 (OPEN-1111). 2026-12-01 (Mac side, State Specific Handling)

## What I need from you (read-only; counts and lines only)
1. Read `dev-probe-wi-20261201-v112-100` (run `probe-wi-20261201`, task 84a2ec031ffc, rev 114) AFTER it has uploaded; say "not uploaded yet" if not. Report: exit state, bills and objects scraped, any HTTP 429 or other error lines (count and first line each), and the total request count if the report shows it.
2. Does the log or report show the 60 s pauses from #399 (every 50 requests)? Quote the lines if any.
3. Is the earlier 10-bill `dev-probe-wi-20261201-v112-capped` read anywhere already? If so, one line with its result.

## Why
#399 (OPEN-1111) cuts Wisconsin's requests and pauses 60 s every 50; the 50/60 values are estimates. This is the first run on an image carrying it at 100 bills.

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Basis: Ramon's standing rule relayed by PM, 2026-12-01 (small read-only probes: up to about 100 bills, dry run first, stop at first block, --record-responses on). Recorded here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
