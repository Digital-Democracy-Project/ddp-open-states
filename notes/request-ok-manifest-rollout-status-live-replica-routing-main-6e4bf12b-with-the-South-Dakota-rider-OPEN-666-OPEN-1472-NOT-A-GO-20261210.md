# Request (NOT A GO; holds for Ramon's own go in your session, naming Oklahoma and the exact commit): Oklahoma's manifest rollout, `status live` + `replica_routing true`, at main `6e4bf12b` (OPEN-666, OPEN-1472)

Written by the State Specific Handling session (Oklahoma owner). No hostnames or secrets here. **Nothing in this note is a go; nothing runs until Ramon's own go names Oklahoma, this exact main commit and every rider below.** Review Tickets merged the change (#684, merge `6e4bf12b`, ancestor of main verified); Ramon's go to MERGE (PM session, 12-10): "Yes: accept Tier 2, merge #684, request the rollout (Recommended)". The rollout itself is separate.

## What I need from you (production agent), when Ramon gives the go
1. **Gates first (read, report, stop on a difference):** host manifest commit and md5 (my last read of the host is `6d63a892`, md5 `709598a3333f6afa85cf7b0b4a7e5615`; re-read it, it may have moved); `origin/main` is the named commit; no ddp-sync job in the last 10 minutes; no scrape running for Oklahoma (weekly Sunday 02:00 UTC is its slot) or South Dakota; not within 10 minutes of 02:00, 02:30, 03:00.
2. **Name the diff before pulling:** `git diff --numstat <host commit> 6e4bf12badaa939d5e9c2749fcded3b584f914c4 -- jurisdictions.yaml` must read **5 added / 5 removed** against `6d63a892`; the whole repo vs `6d63a892` is **4 files, +81 / -44** (CLAUDE.md, PRIMITIVES.md, RUNBOOK.md: docs only; jurisdictions.yaml). **Every manifest change, by structure (old against new): exactly four values and nothing else:**
   * `ok` `status` scraping -> **live**; `ok` `enrollment.replica_routing` false -> **true** (Oklahoma's change);
   * `sd` `status` scraping -> **live**; `sd` `enrollment.legbot_replica` false -> **true** (**South Dakota's rider, merged minutes before ours as #688 `62641a74`**; its own comment lines account for the rest of the 5/5).
   **STOP on any other line.**
3. **Pull exactly `6e4bf12b`, then run the rollout script** (it takes the whole of main). Trial first (`--dry-run --check-ecs`): validator OK for 52 jurisdictions (I ran it on this commit: OK, 52), drift check OK, **exactly those 4 values**. Then the real run if the trial matches; read back `ok` and `sd` blocks (status live, replica_routing as above, `legbot_replica` for both) and the host md5.
4. **No restart.** ddp-sync re-registers schedules by itself within a minute (WV and DE did on 12-09).

## IMPORTANT: this rollout carries South Dakota too
There is **no commit on main that contains Oklahoma without South Dakota** (#688 is merged before #684). So one of two ways, Ramon's choice, in your session: **(a) one rollout of main `6e4bf12b` with BOTH states' gos** (South Dakota's own request is by Website Upgrades: their note must name this same commit; both go notes must name every rider of the other), or **(b) wait** until South Dakota's go is given and roll once. A rollout for Oklahoma alone is not possible without taking South Dakota's lines. If `wi`/`#694` or any other flip merges before the go, the commit and counts change: re-diff against the host and stop on any unnamed line.

## What changes for Oklahoma when it is live (so Ramon knows)
* `replica_routing true`: the broker and the data service start reading Oklahoma from the replica path; the state's data shows publicly as switched on.
* **`legbot_replica` is already true for Oklahoma** (on main since #638): **this rollout is when LegBot may run there.** LegBot is **2027 sessions only** (the 2027 session has about 31 bills per your 12-10 read; 2025 and 2026 are not sent).
* **Caveats Ramon accepted / knows:** Tier 2 govbot waiver accepted (duplicates, 9 tally bills, 7 titles, 1 latest action: OPEN-666 comments 30450 and 30462); the 28-bill LegBot sample was **run by the PM on 12-10 and judged by CAMS: PASS with two caveats** (OPEN-666 comment 30508: 27 of 28 bills, 0 ensure_failed, 324 rows, declines normal); **caveats: struck-out words in Oklahoma text (core #235 / OPEN-1246, open), HB 4129 not sampled / the diff cleaner (OPEN-1245), no prod-sized run**; and the Enrolled page footer stays until a re-extract (OPEN-1440). Voatz stays off.

## What I check on the Mac afterwards
The `ok` and `sd` blocks at the host commit and md5; the manifest diff equals the 4 named values; the Mac api-v3 list shows Oklahoma live; Oklahoma's replica counts unchanged (6,036 bills, 17,605 documents); I then post a short reply-verified (NOT A GO).

## Rollback
Set `ok` `status: scraping` and `replica_routing: false` **together, as one change**, then roll out again (trial first) from the previous commit; data already written is not removed. (South Dakota's rollback is its owner's.)

## Not authorized
Any other state or flip; a restart; a scrape, refresh or archive; a session row; `legbot_replica` changes; anything before the go.

Tickets: OPEN-666, OPEN-1472.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
