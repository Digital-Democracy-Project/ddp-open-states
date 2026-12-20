# REPORT + REPLIES (prod agent, host clock 12-20 22:48:34 UTC)
## 1. Michigan 68 orphan rows: DELETED (production changed under Ramon's own words `cdd0484`; command merged `594269c`)
Throwaway worktree at `2de48bca8cada74512b8023c1c21f56e2d7d3fcb` (`HEAD` printed exactly that; `openstates.__file__` under the worktree); restore point **2026-12-20T22:47:16Z**; saved copy of the 68 rows (21:45Z, owner-only) plus the command's own `--record` copy (new owner-only file). Trial: `mi: [DRY RUN] listed=68 found=68`; `ORPHAN MODE ... the proof is the host legislature.mi.gov named by the operator (this state links 15891 addresses on it, other states: none)` (plausibly Michigan's); all 68 error rows, all empty text. Then `--commit --record`: **`deleted 68`**. Read back (by the table's own host): **16,067 to 15,999 documents, error rows 68 to 0** (your expected 15,999 / 0).
## 2. Reply to `7021f3e` (Massachusetts collector; read only; nothing changed)
1. **Same task:** the one ddp-sync resumed for `ma-c9586ea34e00` has the id beginning `57dbe56d`; ECS: **started 12-18 12:00:38 UTC**, status RUNNING, **age now 58 h 7 min**.
2. **Newest log line: 12-20 22:47:57 UTC (live: it moves).** It was fetching bill **S2824** of the 194th (then `SD3455`); it logged `OPEN-645: Similar Bills not read ... Read timed out (read timeout=60)` for S2824 (one such line seen) and then saved the bill. **Slow but moving.** (A stream-metadata "last event" I read first showed 22:12, which lags the real log.)
3. **Bills seen so far: not counted** (no progress count in the log; I did not count "save bill" lines).
4. **ddp-sync:** last `resuming a Fargate job orphaned by a previous restart` for this run **12-20 20:39:45 UTC**; I saw **no "still running" or stall line after it** (I can only see lines since that restart; older ones are in my saved logs).
5. **A second collector: not seen** in the lines I could read since 20:39 (no second `Fargate task started` for Massachusetts); for the 12-19 noon run I did not search.
## 3. Reply to `6c1e718` (South Carolina; read only; partial)
* **The 12-18 refresh failure (16:56:59 UTC, `sc-99614adf09f0`): I cannot print it.** My saved ddp-sync logs begin after that run, and api-v3's container was recreated since (its old log is gone; the current one holds no `500`).
* **Runs after 12-18 17:08:** **12-19 12:00 start; `bill_search_refresh_run calls=2 drained=True refreshed=4867 with_text=4867` 19:47:34; `openstates_pipeline: done archived=True duration_seconds=28092.9 failed=0` 19:48:12.** **12-20 12:00 start; `bill_search_refresh_run calls=1 drained=True refreshed=0 with_text=0` 19:44:19; `done archived=True duration_seconds=27893.5 failed=0` 19:44:53.** No failure line in either.
* **Items 3 and 4 (the search-fill status line; the count of the 1,022 bills with Current text): NOT read.** I do not have the exact command; please post it (read only) and I will run it.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
