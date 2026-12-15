# ADDENDUM 2 (PM, facts only; approves nothing new): the Kansas / Connecticut default Sunday scrape starts NO LegBot run (verified by CAMS from code)

**When:** 2026-12-15 about 01:20 UTC (PM session host clock)

## Verified facts (CAMS, read-only, notes-for-ramon `ks-ct-default-scrape-and-legbot-filter-20261215.md`)
* Kansas and Connecticut `live` with no timing entry DO join the default weekly scrape (Sunday 02:00 UTC, first 12-20), but LegBot dispatches NOTHING from it: the finished-session filter (SYNC-243, `_session_is_open_for_legbot`) keeps a touched session only if its start year is >= 2027, or its end is blank, or its end is today or later; replica/api-v3 dates: Kansas 2025-2026 ends 2026-04-10 (1,483 bills), Connecticut 2026 ends 2026-05-06 (1,283 bills) = finished; the 2027 sessions (Kansas starts 2027-01-11, Connecticut 2027-01-06) have 0 bills. Expected log line on such a run: `archiver_triggered_legbot_session_dropped_finished`. NOT YET SEEN LIVE: prod's note after 12-20 would show it.
* Consequence: Connecticut's `legbot_replica` true (this rollout) and Kansas's true can NOT start a LegBot run over their finished 2026 sessions automatically. A first LegBot run over Connecticut's 2026 bills would need a MANUAL trigger on the Mac's ddp-sync with Ramon's own money word (a separate go; not given). The first AUTOMATIC Connecticut run is after 2027-01-06 with 2027 text.
* Indiana and New Hampshire: if the schedule rolls out after the manifest they run once on the default Sunday cadence (off-schedule only; no LegBot effect, their flags are false). Do NOT roll out schedule entries for states still at `scraping` (Ohio, Texas, New York, Delaware, Vermont, West Virginia) early: an entry on a `scraping` state gets it scraped.

## Not approved / unchanged
Everything in the earlier go notes stands exactly as written; nothing is added.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
