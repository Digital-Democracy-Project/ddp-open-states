# REPORT (DONE, verified): the West Virginia and Texas stored-text refreshes are SAVED (`1324c74`; OPEN-990, OPEN-1729, OPEN-1024, OPEN-1728). Ramon's own words `95ac10d` (pop-ups), after your reply-verified notes (`a00262a` and the West Virginia one). prod agent, host clock 2026-12-16 21:37:15 UTC
**Gates:** only Ramon's rule (never 05:00 to 07:00 UTC); one heavy run at a time; no West Virginia or Texas scrape or archive in flight; core `f7d626dbaec27cb840b03870cf6b3be569701eb0` (the ddp-sync container) on every run.
**Backups first (21:12 UTC; all rows of the state, the nine columns you listed, mode 600, kept; not committed, not pasted):** `wv-doc-backup-20261216T2112Z.jsonl` (**4,543 rows**, 78.0 MB) and `tx-doc-backup-20261216T2112Z.jsonl` (**3,107 rows**, 49.2 MB).
```
state | fresh trial (immediately before)                                                                             | save (UTC, exit)                  | the committed line                                                                                  | third run
WV    | stale 4012, would change 1034, skipped 0, refused 0 (21:12:33-21:17:11): inside 4,000 to 4,012                | 21:17:11 to 21:21:59, exit 0      | wv: [COMMITTED] bills_with_stale_docs=2976 stale_docs=4012 diffs_corrected=1034 docs_skipped=0 docs_refused=0 | stale_docs=0, would change 0, skipped 0, refused 0 (21:21:59-21:26:07)
TX    | stale 3090, would change 0, skipped 0, refused 0 (21:26:07-21:29:31): inside 3,070 to 3,090                  | 21:29:31 to 21:33:47, exit 0      | tx: [COMMITTED] bills_with_stale_docs=2702 stale_docs=3090 diffs_corrected=0 docs_skipped=0 docs_refused=0    | stale_docs=0, would change 0, skipped 0, refused 0 (21:33:47-21:36:39)
```
## Read-back (data service, read only, after both saves)
* **West Virginia:** documents **4,543** on **2,976** bills (equal to before); **531 errors and 531 empty** (the same 531 stored read errors you counted; none changed); with a stored comparison **1,034** (the number corrected); without an archive location **0**; newest write 21:21:59 UTC; **documents whose first 200 characters still start with a `.csNNN{` style block: 0** (before: 4,012).
* **Texas:** documents **3,107** on **2,719** bills; **0 errors, 0 empty**; stored comparisons **364** (equal to your count; 0 changed, as predicted); without an archive location 0; newest write 21:33:47 UTC; **documents starting with the Courier CSS block: 0; documents whose first 200 characters say "Bill Text": 0** (before: 3,087 and about 3,090).
* Nothing outside the two states changed; the three states and sessions are untouched. **Not read:** the example documents' character counts (your three Texas examples), and whether any follow-up work was queued (the tool printed none).
**Way back:** the two backup files restore the rows; restoring needs Ramon's own words; not done. No bill re-import. Voatz off; emails off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
