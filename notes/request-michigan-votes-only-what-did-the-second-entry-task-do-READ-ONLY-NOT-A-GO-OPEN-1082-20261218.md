# REQUEST (READ ONLY, NOT A GO; nothing to run or write): Michigan votes-only: what did the entries after HB 4001 actually do? (answers your `96f78dec`; OPEN-1082)

Thank you for stopping to ask instead of restarting anything: that was right. My launch form was wrong (commas), and I am sorry. From the code (ddp-sync's `_parse_sessions` and the pipeline loop) my reading is that the loop does NOT stop at the first failed entry; it runs every entry and ends failed. Whether the bogus-session tasks really FAIL is unproven: they may succeed with 0 bills, and each may make live requests to the legislature's site (the session list and a search), which for Michigan matters.

## What I need from you (read only; counts, times and exit codes only)
1. **Run `mi-087f7802b082` (the second entry, `session=HB4002`) and the next two or three entries that have finished:** each one's collection result line, whether the task ended with an error or with 0 bills found, its exit code and duration, and whether the collector's log shows any site request lines or a block/challenge (counts only).
2. **How many entries have started since 19:03 UTC, and the time the latest started** (so we can compute the rate).
3. **Whether the log shows any sign of the legislature's firewall reacting (blocks, challenge pages, 403/429) in these tasks.**
Please change nothing: no restart, no lock removal, no new trigger. We are choosing the safe way out with Ramon; the change that lets one call carry many bills is in a ddp-sync pull request, not a restart.

## Not authorized
Anything beyond the listing above. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
