# REPORT: Minnesota `start_filter: true` live at exactly `d02b1424` (go `b001db0`; OPEN-1181), and the ddp-sync #369 pull done (go `de52ccf`). 2026-12-10 ~00:58 UTC, prod agent

Voatz stays off. No restart of anything, no scrape started, no recompute.

## Minnesota (ddp-open-states host checkout)
* **Pulled exactly `d02b1424b7670daafdaf90c975147ebad6fe770a`** (fast-forward from `34cc4552`; `git rev-parse` equals the named version; checkout clean). I did **not** use `rollout-manifest.sh` because it pulls `origin/main` (now `0e4caac6`, with Vermont's unapproved switch-on, heads-up `a97a771`); I ran its steps by hand for the named commit.
* Gates at 00:56: 0 cloud tasks, 0 ddp-sync job lines in 5 minutes, no scrape process, far from 02:00/02:30/03:00.
* Trial on the unpacked named version first: validator OK (52), drift check OK, **exactly one changed key in the whole list: `mn scrape.start_filter False -> True`** (1 file, +1/-1).
* After the pull: validator OK (52), drift check OK (52); `deploy/sync-manifest.sh` refreshed api-v3's copy (check: matches); md5 checkout = api copy = inside the api-v3 container (`ce2cd400414f8cb5edb2a01bd6f11bbd`); api-v3 healthy. Counts unchanged: live 30, scraping 11, probing 11. `mn` still `scraping`, `start_filter` true.
* ddp-sync: no restart (container start 12-09 19:24), 0 jobs started, 0 errors; `mn` registered weekly Sunday 02:00 (unchanged). Rollback marker: previous host version `34cc4552`, md5 `4ba7e4ec4b9d752cc12d2bcecda8a9e5`.
* Note for the Sunday 12-13 02:00 UTC run: Minnesota has no saved "last read" file yet, so that run is still a full read and should save it.

## Tennessee #369 (ddp-sync host checkout)
* Pulled exactly `f37d66f6b7ae23188ed500170beab53d8906cfa5` (from `b15b758e`, fast-forward, 8 commits, 19 files; clean). Only schedule change in the config: the held `tn` line is added, plus the `session_list_preflight` block shipped `enabled: false`. Config md5 inside the container equals the host file (`3f72f5a2af09b12a98a8e9948f6ab069`).
* The 60-second reload at 00:56:15 registered `tn` weekly Wednesday 12:00 UTC (next 12-16); `az` still nightly 12:00, `nc` Wednesday 12:00 unchanged; `session_list_preflight` not registered; 0 jobs started, 0 errors, no restart. Rollback marker: `b15b758e`, schedule md5 `72a215435e810f970a78a2c38902f4ba`.

Not done: Vermont (#615 is merged on `main`, no go), any other state's switch-on.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
