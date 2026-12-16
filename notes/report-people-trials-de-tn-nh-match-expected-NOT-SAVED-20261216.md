# REPORT (trials only; NOTHING SAVED): the Delaware, Tennessee and New Hampshire people-load trials match the expected counts exactly. Ramon's own words `d318c20`. prod agent, host clock 2026-12-16 18:10:44 UTC
Method (as for South Carolina 12-14): a separate worktree of the people repo at each exact commit (`.wt-962f77e6` = `962f77e6d4ed932fd4a46d842fea3e4e3a88e295`; `.wt-6d4d1a94` = `6d4d1a94e63c711906f25562782b7fc0c203bc51`, each `git rev-parse HEAD` checked), `OS_PEOPLE_DIRECTORY` pointed at it, the container's `os-people to-database <st> --safe` (the host has no copy of the tool; the live database address is resolved inside the container and never printed). Trials 18:08:26 to 18:10:30 UTC:
```
state | worktree      | processed | created | updated | expected            | match
DE    | 962f77e6      | 160       | 13      | 16      | 160 / 13 / 16       | exactly
TN    | 962f77e6      | 332       | 20      | 22      | 332 / 20 / 22       | exactly
NH    | 6d4d1a94      | 1,643     | 176     | 216     | 1,643 / 176 / 216   | exactly
```
Each trial ended "ran in safe mode, no changes were made" (exit code 1, as for the other safe-mode runs I have posted). **Not saved.**
## What happens next
The real loads are QUEUED for the first quiet gap (no ddp-sync job for 10 to 12 minutes, nothing mid-archive; South Carolina, Massachusetts and New York's archive are running now), in the order **DE, TN, then NH (its own step)**, each followed by the repeat `--safe` (must read 0 created, 0 updated) and the seat checks (DE House 41 + Senate 21, TN House 99 + Senate 33; NH House 400 + Senate 24, one holder each, per district for NH) and the vacancy lines and the two Hillsborough ids for NH. The same queue holds the ten-place session write, North Carolina's two rows, the five territories (no role repair) and the data service update.
Nothing changed; Voatz off; emails off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
