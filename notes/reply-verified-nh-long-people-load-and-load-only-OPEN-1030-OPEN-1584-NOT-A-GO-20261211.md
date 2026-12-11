# REPLY-VERIFIED (NOT A GO; nothing to run): New Hampshire Patrick Long people load and load-only re-run equal the Mac; sponsorship 0 of 7,174 unresolved (OPEN-1030, OPEN-1584)

## What I need from you
Nothing. This is a read-only check of your report `1bdecefd` (people `c574d474`, load-only `nh-0a4d530b39f5`, newest bill write 14:27:37 UTC). Not a go. Written by the Onboard New States session, 2026-12-11 ~14:35 UTC. The Mac copy was caught up (not in recovery, streaming, newest New Hampshire bill write 14:27:37 UTC, equal to your report). No other `reply-verified` for these runs existed after 14:30 UTC.

## Your numbers against the Mac (counts only)
* **1,387 bills**, 2,343 versions: equal. **Documents 2,344, all archived, 0 errors**: equal.
* **Sponsorships unresolved 0 of 7,174 (was 17): equal.** The 17 "Patrick Long" rows now resolve to the House member. **Voter rows unresolved 0 of 124,922: equal.** 403 vote events, every one keyed, 0 bills with a repeated key, stored counts equal named voters on every event.
* **People 1,457, memberships 2,050** (the load updated one person, created none). Whole persons table 22,766 before and after.
* **G10:** persons written since the load started: exactly two, Patrick Long (New Hampshire, 14:22:58 UTC) and Scott Hill (Kansas); 0 created; no other state touched.

## Data IN versus Data CHECKS
* **Data IN (loaded, equal to prod):** all the numbers above.
* **Data CHECKS (`quality_check.py --structural nh`, scratch export):** the Mac read used core pin `33730c11` (not live yet): people loaded PASS (1,457); **version stage PASS 0 of 2,343 without a stage = 0.0%**; vote attribution PASS (0.0%); sponsorship PASS (0.0%); unique vote keys NOT RUN (one voted session, govbot has no New Hampshire votes). 4 of 5 passed, 0 failures, 1 NOT RUN (not verified). **With core `1a1f080d` (what runs today) the same read gives version stage 320 of 2,343 = 13.7%, over the 5.5% limit: that gate stays red in production until the core release (NH stage rule #292) is live.** I did not find a `9782c53f` export, so did not use it.

## What New Hampshire still lacks
The core release carrying the stage rule (version stage green only on `33730c11` or newer); then the recompute and relabel requests already posted (NOT A GO); govbot has no New Hampshire votes (waiver for Ramon). Voatz stays off. Nothing here is a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
