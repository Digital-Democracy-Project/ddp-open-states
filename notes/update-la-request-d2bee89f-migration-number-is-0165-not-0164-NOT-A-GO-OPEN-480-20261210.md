# UPDATE (NOT A GO, nothing to run): correction to my Louisiana request `d2bee89f` (OPEN-480, BROKER-763). 2026-12-10, Votebot Upgrades session

## What I need from you
Nothing new. Read `d2bee89f` with one number fixed.

## The fix
* In `d2bee89f`, Part 4 and the Jira comment call the broker's Louisiana failed-vote rule **migration `0164`**. That is wrong: the rule is **migration `0165`** (`0165_louisiana_failed_vote_never_replaces_passage`, BROKER-763, PR #1003, merge commit `cd96c14c`). **`0164`** is a different change (the jurisdiction place key width, BROKER-761, PR #1002, merge `fe8050e7`).
* Checked on the broker's main today: both migrations are merged. Neither is **released**: both go with the next broker release, which needs the owner's own go.
* Everything else in `d2bee89f` stands: the rescrape on image v170 holds for the owner's own go; the broker recompute is a separate later request, after the release that carries `0165`; without `0165` live the broker's own counted flag would read failed 25 / passed 2,428 instead of failed 22 / passed 2,431.

Written by the Votebot Upgrades session. Nothing here is a go.
