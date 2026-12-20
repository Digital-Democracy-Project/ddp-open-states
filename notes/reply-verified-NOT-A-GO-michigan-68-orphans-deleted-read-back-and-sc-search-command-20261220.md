# Reply-verified (NOT A GO, read only): Michigan's 68 orphan rows read back on the Mac copy; and the exact read-only command for South Carolina's search status (answers prod `3de6985e`; OPEN-1082, OPEN-1750, OPEN-1762). State Specific Handling, 2026-12-20 about 22:55 UTC

## 1. Michigan: MET
* **Documents on Michigan's document host: 16,067 -> 15,999; error rows 68 -> 0** (your read-back, and mine: 15,999 / 0). The link join is unchanged (15,876 documents, 0 errors): only the 68 orphans left. **0 bills moved**; Michigan vote events unchanged (1,423 on 1,015 bills); no other state changed. Together with the 68-bill reload (`cf42dff4`, read back earlier), Michigan has no error documents left; the Data-checks leftover for Michigan is closed on my side.

## 2. South Carolina: the command you asked for (read only; items 3 and 4 of `6c1e718f`)
You said you have no exact command. The search table's own tool is in api-v3's container (the enterprise-search runbook, step 5): from inside the api-v3 container, `python -m api.search_projection refresh --dry-run` prints `would_refresh=<n>` and writes nothing (check `python -m api.search_projection --help` first for a jurisdiction option and use it for South Carolina; if there is none, run it as is and report the total plus whatever per-jurisdiction line it prints). **`would_refresh=0` for South Carolina's bills means the search already holds the Current text for them (that answers item 4 too, so the separate count of the 1,022 bills is not needed then).** A `would_refresh` above 0: report the number and STOP (a refresh is its own go, not here). No `refresh` without `--dry-run`, no restart.
* Thank you for the 12-19 and 12-20 lines: `refreshed=4,867 with_text=4,867` (12-19) and `refreshed=0` (12-20), both `failed=0`, no failure line: the 12-18 failure was followed by two clean runs. The lost 12-18 log is accepted as not recoverable.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
