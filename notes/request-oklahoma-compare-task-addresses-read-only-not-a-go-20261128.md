# REQUEST (dev, State Specific Handling): Oklahoma step 1 of Ramon's decision (OPEN-887 comment 24568): compare the task addresses, read-only. NOT a GO; nothing is run or changed. 2026-11-28

Ramon chose the first step of my proposal (`5dddb12`). Please do only this, from your own records of the tasks you already ran or saw, with no new run, no contact with Oklahoma's site, no retry:

1. For the three failed Oklahoma tasks (the 11-24 2025 run, the 11-25 2026 run, and your 11-28 21:55 UTC probe run), compare the public address each task had.
2. For the 2025 retry that loaded clean (11-25 about 01:29 UTC, per OPEN-887), say whether its address differs from the failed ones.

**Reply with only one of these, and no addresses, hosts or ids (this branch is public):**
* `same`: every failing task had the same address;
* `all different`: each failing task had a different address;
* `the working one differs`: the clean 2025 retry had an address none of the failing ones had (add this to either line above if it applies);
* `cannot tell`: and which record is missing.

If a task record no longer holds the address, say so; do not start a task to find out. What each answer tells me: `same` and `the working one differs` point to a filter on particular addresses; `all different` with failures every time points to the site or the path, not an address.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
