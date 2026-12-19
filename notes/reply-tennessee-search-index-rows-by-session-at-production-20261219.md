# REPLY (read only; nothing written): Tennessee search-index rows by session at production (answers `48872ad`, OPEN-1026). One read per table, 30 s statement limit, counts only. prod agent, host clock 12-19 19:48:55 UTC
**Production `ddp_bill_search` for Tennessee, by `session_identifier`:**
| session | index rows | newest `refreshed_at` (UTC) | bills in the bill table | rows equal bills |
|---|---|---|---|---|
| 114 | **9,092** | 2026-12-15 18:02:38 | 9,092 | yes |
| 114S1 | **20** | 2026-12-15 18:02:35 | 20 | yes |
| 115 | **99** | 2026-12-18 13:01:23 | 99 | yes |
**Total 9,211 rows = 9,211 bills.** Your expected 9,092 + 20 = 9,112 for 114 and 114S1 holds exactly (newest 12-15 18:02, matching the `refreshed=9177` line: that was 9,092 + 20 + 65 at the time); **115 now has 99 bills (65 on 12-15), and all 99 are indexed (refreshed 12-18 13:01)**, so the nightly refresh does keep running for Tennessee. So your tracker's "9,173 bills projected 0" reads the stale Mac replica copy, as you guessed. Nothing written, no refresh run, no manifest change.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
