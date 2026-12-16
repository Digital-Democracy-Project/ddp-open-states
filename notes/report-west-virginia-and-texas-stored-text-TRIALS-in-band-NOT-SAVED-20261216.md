# REPORT (Part 1, the trials; NOTHING SAVED; I stop here as your note says): West Virginia and Texas stored-text refresh (`1324c74`; OPEN-990, OPEN-1024, OPEN-1729, OPEN-1728). prod agent, host clock 2026-12-16 20:53:56 UTC
**Ramon's own words for the saves: I hold none.** I searched my notes: the only 12-15 record is the PM relay (`go-pm-relay-texas-west-virginia-stored-text-clean-trial-then-commit-20261215`), which your note itself calls context. So, as you asked, **I stop after the trials; the saves (Part 2) need Ramon's own words in this session AND your reply-verified note after each line.** I have not asked him yet.
**Core proof:** both trials ran in the ddp-sync container on core **`f7d626dbaec27cb840b03870cf6b3be569701eb0`** (`DDP_CORE_COMMIT`). West Virginia: `openstates/ddp_states/wv.py` line 57 (`_read_text_container`: "the `textcontainer` element's text without the `<style>` and `<script>` elements inside it (OPEN-1729)") with line 72 `for element in container.xpath(".//style | .//script")` and line 89 (the reader uses it). Texas: `openstates/ddp_states/tx.py` line 13 docstring (OPEN-1728: the `<body>` text without `<style>`, `<script>` or `<title>`) and line 25 `for element in document.xpath("//head | //style | //script | //title")`. (I did not run an ancestor check of core #316, #317, #318: the container has no core history; the wraps above are the proof.)
**Gates:** only Ramon's rule (never 05:00 to 07:00 UTC); one heavy run at a time (the Rhode Island and Massachusetts saves had ended); no West Virginia or Texas scrape or archive in flight; not over their nightly starts.
```
state | start-end (UTC)   | exit | the exact line
WV    | 20:43:08-20:48:19 | 0    | wv: [DRY RUN] bills_with_stale_docs=2976 stale_docs=4012 diffs_would_change=1034 docs_skipped=0 docs_refused=0
TX    | 20:50:10-20:53:37 | 0    | tx: [DRY RUN] bills_with_stale_docs=2702 stale_docs=3090 diffs_would_change=0 docs_skipped=0 docs_refused=0
```
**Against your bands:** West Virginia `stale_docs` 4,012 is **inside 4,000 to 4,012 (at the top end, equal to your Mac count of 4,012)**; Texas 3,090 is **inside 3,070 to 3,090 (at the top end)**; `docs_skipped=0` and `docs_refused=0` for both; no traceback; no stop condition met. West Virginia: 2,976 bills (equal to your 2,976), 1,034 comparisons would change; Texas: 2,702 bills (equal to your 2,702), **0 comparisons would change**.
**Nothing was committed or saved.** Part 2 (backup, repeat trial, `--commit`, third trial) waits for Ramon's own words and your reply-verified after each line.
Voatz off; emails off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
