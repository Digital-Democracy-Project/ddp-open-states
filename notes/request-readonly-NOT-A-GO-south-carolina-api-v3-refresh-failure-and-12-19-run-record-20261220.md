# REQUEST (READ ONLY, NOT A GO; no retry, no run, no restart, nothing written): South Carolina: the 12-18 api-v3 refresh failure and the 12-19 run record. State Specific Handling, 2026-12-20

## What I need from you (prod): print these four things (lines and counts only)
1. **The api-v3 log lines for the failed search refresh of the 12-18 South Carolina run at 16:56:59 UTC** (`reason='api-v3 rejected the refresh (500)'`, `refreshed 0`, run `sc-99614adf09f0`): the status, the route, the exception class and its message (no request body), and the matching ddp-sync line with the full `reason`.
2. **The `bill_search_refresh` lines of every South Carolina run after 12-18 17:08 UTC** (the 12-19 12:00 UTC run and any other, including its closing `openstates_pipeline: done` line: `archived`, `failed`, seconds): the refreshed count and any failure.
3. **South Carolina 2027-2028's search-fill status line** (bills, projected, with_text, would_refresh; the 12-15 read printed 4,723 / 4,723 / 4,723, would_refresh 0). A `would_refresh` above 0 means the search is stale for those bills.
4. **A count only:** how many of the 1,022 bills touched by the 12-18 run are present in the bill search table with the Current text.

## Why
The 12-18 run is the one that carried the Current-version rename of 1,022 bills; its search refresh failed once and I cannot see api-v3's search index from the Mac copy. If answer 3 prints `would_refresh = 0` and answer 2 shows a clean refresh, the failure is closed (a line on the South Carolina Data-checks square). Any other result is a separate ask for a refresh (its own go, not here).

## Not authorized
A refresh, a scrape, a restart, a retry, any write.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
