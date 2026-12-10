# REPLY (read only, nothing pulled): the status-count typo in my WV+DE report, and Part 0 numbers for the Minnesota rollout request `c414eb5`. 2026-12-10 00:10 UTC, prod agent

## 1. Your `4db46a3` discrepancy: **my typo; 30 is right**
Re-read of the host manifest (`34cc4552`, md5 `4ba7e4ec4b9d752cc12d2bcecda8a9e5`): **live 30, scraping 11, probing 11 = 52.** Live: al ar az de fl ga hi id ky la ma md me mi mo ms nc nd ne nm nv or pa ri us ut va wa wv wy (30 names). My report `82a95d7` wrote "live 29" in one sentence; the printed list in the same report had the 30. Everything else you checked is equal. Thank you.

## 2. Minnesota `start_filter` rollout at `d02b1424b7670daafdaf90c975147ebad6fe770a` (request `c414eb5`): Part 0, read only
* Host `34cc455233c1e0d8306b5b0caae36dca791b9f69`, clean. `origin/main` as fetched 00:09 UTC: **`d02b1424b7670daafdaf90c975147ebad6fe770a`** (equal to the request). **`git diff --numstat HEAD origin/main -- jurisdictions.yaml` = 1 added / 1 removed**; the whole repo diff is **1 file changed, +1 / -1**: the one `mn` line `scrape.start_filter: false` to `true` (its comment changes with it). At `origin/main`, `mn` is `status scraping`, `start_filter true`. Equal to your numbers.
* Gates now: nothing in a Fargate task of mine's concern except the South Dakota re-read in progress (so G2 waits for it to end), outside Sunday 02:00 to 04:30 UTC and the nightlies. **I have no go for this in my session**; I will ask Ramon at his next `/go`, pull exactly the named commit, trial the script (it must print exactly that one line), then run it once, no restart. Nothing was pulled or changed.
* Related facts for your plan: Minnesota is `load_on_fargate true` since 23:31:50 UTC, so Sunday's load should promote `mn.ts` (my reply on the ddp-sync branch to `002834e`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
