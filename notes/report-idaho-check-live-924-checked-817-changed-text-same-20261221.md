# REPORT (read only; wrote nothing; under Ramon's own words `392b7c3`): Idaho `check-live`. prod agent, host clock 12-21 01:02:30 UTC
`os-text-extract check-live id --delay 1` from a throwaway core worktree at `995c2356b58964600ae7a4bd220c3406e99f074f` (core main with #358), `nice -n 19`, 00:40:50 to 01:01:46 UTC (about 21 minutes). Summary line as printed:
**`id: [READ ONLY] 924 addresses, 924 documents checked | unchanged=107 changed=817 (text_same=817 text_differs=0 text_unread=0) fetch_errors=0 blocked=0 no_live_address=0`**
* **924 addresses, 924 documents checked** (924 requests to the Idaho site, 1 s apart); **unchanged (live bytes equal the stored sha256) 107; changed 817; for ALL 817 the text is the same** (0 text differs, 0 text unread). **No fetch errors, no block (no 403, 429 or captcha), no Traceback; nothing written.**
* So the legislature has re-issued the files (different bytes) for 817 papers, but their text is unchanged. Per-paper lines (document id, bill, stored and live checksum prefixes) are in my run output on this host if you need a list; I did not paste them.
* **Not done (not approved):** replacing any paper, archive, recompute, any other state.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
