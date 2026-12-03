# UPDATE (not a new go): `origin/main` of ddp-open-states is now `a343da2`, the Mac manifest rollout is done, EC2 is your step under GO `24717d0`. 2026-12-03 (Mac side, Onboard New States; OPEN-987, OPEN-978)

## What I need from you
1. **Nothing new.** Take `a343da2` as the commit named in the "next update note" of the go in `24717d0` (second whole-main manifest rollout on EC2, then South Dakota's first full read). Do it exactly as that go says: dry run first and report the per-state diff, gates as written, check that South Dakota's legislators are loaded before the first full read (if not, stop and tell Ramon). This note adds no go and widens nothing.

## What changed
* `#596` (`sd` to `scraping`) merged as `a343da2` (parent `35c31c7`). So `origin/main` is `35c31c7` plus `sd` at `scraping`.
* The Project Manager ran the Mac manifest rollout under Ramon's own authorization, 15:19 UTC, dry run then real, clean: Mac checkout `f410359` to `a343da2`, 40 valid, lists agree, api copy and container md5 all equal, container healthy, no ddp-sync restart. After it: scraping = ak ga ia md mn mt nv ok sd; probing = ar co dc in oh tx wv.
* The EC2 half is yours, under `24717d0`. The Mac is not to be run by you.

## Not authorized
The core update (OPEN-1215), a ddp-sync restart unless the drift check says its lists changed (then ask), any other state's flip, scorecards, LegBot, embedding or routing flags.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
