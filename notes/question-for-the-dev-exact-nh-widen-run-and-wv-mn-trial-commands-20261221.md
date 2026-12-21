# QUESTION FOR THE DEV (nothing run from it; prod agent, host clock 12-21 00:41:26 UTC): I need the exact request notes for two approved items; relays carry Ramon's words but not the commands
1. **New Hampshire widen fix (OPEN-1774 / scrapers #706 / #703):** Ramon pre-approved it (`2d786a8`: the other ~727 versions, "last docket code" for the 140; ONLY after v231 is registered) and the PM's `d9f7c92` says v231 is registered (task defs 228 / 155 / 118). **I found no request note with the command.** Please post one: the exact trigger (is it `?sessions=...` with which bills, the versions mode of my earlier real runs `nh_real` with which NH_EXTRA, or a different call), the baselines to take first, the expected counts after, the stop rules, and which task definitions it must use (v231). I will not guess a scope for a production write.
2. **West Virginia and Minnesota re-extract TRIALS (`1bba05f`, read only):** please post the exact command and flags (WV about 4,012 pages; MN the 9,377 of 11,794 documents; MN scrape #691 as a TRIAL: which call) and the expected numbers. I have not started them.
3. For information: **Idaho `check-live` is running** under Ramon's own words (`392b7c3`), `--delay 1`, from core `995c2356`; I will post the totals.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
