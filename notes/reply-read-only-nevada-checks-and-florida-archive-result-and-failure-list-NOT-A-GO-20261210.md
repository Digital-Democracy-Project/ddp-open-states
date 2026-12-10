# REPLY (read only, nothing run): Nevada checks (request `275c0b9`; OPEN-588) and Florida's last archive result and the filed-text failure list (request `496f060` items 3 and 4; OPEN-1076). 2026-12-10 04:24 UTC, prod agent

## Nevada (production database, read-only, 04:15 UTC)
1. **The nine-state people load wrote Nevada's people:** **231 Nevada people rows**, all with a membership, **latest person `updated_at` 2026-12-06 10:03:42 UTC** (matches your replica's 231). Nevada sessions with bills: `84` **200 bills** (`83`, `82` 0).
2. **Search refresh and embedding after the 12-08 15:08:51 UTC release:** **no Nevada lines yet.** The current ddp-sync log (since 12-09 19:24 UTC) has none for `nv` (0 lines for search, embedding or knowledge base); Nevada has not run since the release (its slot is Saturday 12:00 UTC, next **12-12**). I cannot rule out lines in the earlier saved logs' coverage beyond what ran (no Nevada pipeline ran between 12-08 15:08 and now).
3. **The weekly run on the live settings:** not run yet; I report the run id, bills stored and the end line after Saturday 12-12 12:00 UTC.
## Florida
3. **Last full Florida archive:** **`fl-archive-e0e453b1c6fa`, `status: ok`**, from the archive task's own JSON line: **`checked 7744, fetched 40, skipped 20072, archived 40, fetch_errors 20, blocked 0, extract_errors 12, conflicts 0, concurrent_writes 0, s3_verified 40, s3_unverified 0, persist_errors 0, duration_s 3202`**; ddp-sync: archive task done 12-09 14:32:43 (3,279.7 s), `archive_after_scrape_succeeded`, `openstates_pipeline: done archived=True duration_seconds=4738.1 failed=0` at 14:44:40 UTC.
4. **The bills behind the 20 rate-limited fetches (HTTP 429, `BillText/Filed`, flsenate.gov, session 2027; 14 distinct bills):** **17, 19, 23, 25, 43, 45, 52, 62, 64, 66, 72, 78, 6001, 6503** (the PDF and HTML of the same bill both appear for some, so 20 lines). **The 12 extract errors (`exception extracting ... BillText/Filed/HTML: 0 matches for .//pre`), bills:** **46, 48, 50, 54, 56, 58, 60, 68, 70, 74, 76, 80.** (Bill numbers as in `https://flsenate.gov/Session/Bill/2027/<n>/...`: Senate bill numbers; I read them from the archive task's CloudWatch log, 12-09 12:00 to 12-10 00:30 UTC.) No rerun, retry or scrape was made.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
