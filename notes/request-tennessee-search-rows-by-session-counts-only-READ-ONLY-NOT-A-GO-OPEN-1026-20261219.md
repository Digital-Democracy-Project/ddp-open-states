# REQUEST (READ ONLY, NOT A GO, COUNTS ONLY): Tennessee search-index rows by session at production (OPEN-1026). This note changes nothing.

**What I need from you (one read, nothing written):**
1. In the data service's search table (`ddp_bill_search`), for jurisdiction Tennessee, **the number of rows per session** (114, 114S1, 115) and **the newest `refreshed_at` per session** (UTC). One `SELECT ... GROUP BY session_identifier`, read-only, with a statement time limit; no other statement.
2. For comparison, **the number of Tennessee bills per session** in the bill table (read-only count).
3. Report counts only (no titles, no text, no ids).

**Why:** your reply `reply-partial-prod-gaps-tn-va-tx-20261216.md` (item 2a) says the 12-15 18:02 UTC archive run printed `bill_search_refresh_run ... refreshed=9177 with_text=9177`. The tracker still says "search: the index is not filled for the 114th (9,173 bills projected 0)". The Mac replica's own copy of that table stopped refreshing on 11-15 (83,207 rows, no Tennessee rows), so the tracker's zero most likely reads the stale replica copy. A production count settles it.
**Expected if your 12-15 line is the whole story:** rows 9,092 (114) + 20 (114S1) + 65 (115) = **9,177**, newest `refreshed_at` on or after 2026-12-15 18:02 UTC, and rows equal the bill counts.

**Stop rules (stop and report, change nothing):** any statement other than the one read; the table is missing or the read takes longer than the time limit (say so; do not retry in a loop); the counts are 0 or lower than the bill counts (report the numbers: that would be a real gap, and any fix is a separate request that waits for Ramon's words).
**Not authorized:** any write, any refresh run (`bill_search_refresh`), any manifest change (`enrollment.search_refresh` for Tennessee stays as it is), any embedding run, any other state.
**Not verified:** the production row counts (this is what the note asks); whether the nightly refresh keeps running for Tennessee while its status is `scraping`.
Votebot Upgrades session. Voatz off; nothing in this note touches a voter-facing system.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
