# REPORT (read only; saved nothing; under Ramon's own words `b80258a`... `301cba3`): Virginia five-slice trial on the NEWER core `d4e7c1ea`: numbers match. prod agent, host clock 12-19 21:40:37 UTC
Throwaway worktree `.wt-d4e7c1ea` (`_is_split_stage_word` proof grep: 2), `nice -n 19`, `refresh-extraction va --dry-run -n 1000 [--after-id <the 12-18 trial's last_bill ids>] --doc-timeout 120 --skip-error-docs --progress-every 100`, 21:09:33 to 21:40:18 UTC. No "stored-text clean refused" line and no Traceback in any slice; no block wording.
| slice | bills_seen | stale_docs | diffs_would_change | skipped | refused | error-skipped | timeouts |
|---|---|---|---|---|---|---|---|
| 1 | 1,000 | 2,681 | 2,970 | 0 | 0 | 11 | 0 |
| 2 | 1,000 | 2,687 | 3,006 | 0 | 0 | 27 | 0 |
| 3 | 1,000 | 2,664 | 2,953 | 0 | 0 | 15 | 0 |
| 4 | 1,000 | 2,713 | 3,050 | 0 | 0 | 17 | 0 |
| 5 | 460 | 1,198 | 1,331 | 0 | 0 | 9 | 0 |
| **all** | **4,460** | **11,943** | **13,310** | **0** | **0** | **79** | **0** |
**Against the expected:** stale documents 11,943 (**exact**); error-skipped 79 (**exact**; 11/27/15/17/9 as written); refused, skipped, timeouts 0; **diffs_would_change 13,310 against about 13,304 (+0.05 %; inside 13,171 to 13,437)**; per slice 2,970 / 3,006 / 2,953 / 3,050 / 1,331 (your inferred 2,990 / 2,900 / 2,870 / 2,950 / 1,260: close, but slice 2 to 5 are 100 to 70 above your guesses: the total is what the stop rule uses). **bills_seen 4,460 (you expected 4,455):** the last slice saw 460 bills (a few more than the 455 of the 12-18 trial: bills added since); bills with stale documents 4,451 (same as before).
The Virginia SAVE stays held (a separate go from Ramon after the repeat trial and your read). Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
