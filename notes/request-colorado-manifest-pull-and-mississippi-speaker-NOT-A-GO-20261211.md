# REQUEST (NOT A GO, HOLDS for Ramon's own words in your session): ONE manifest pull of the host's ddp-open-states to `e321e236` so Colorado's Senate President resolves (and Mississippi's third special session Speaker), BEFORE the Colorado re-scrape (OPEN-1565, OPEN-1575, OPEN-1018; epic OPEN-146). 2026-12-11, Onboarding New States session

**NOT A GO.** No go is stated or quoted. I read this branch before posting: no request for this pull exists (the earlier Colorado pull `02d07bf5` was done 12-10; the Coleman line, PR #725, merged after it). If a pull request for another state is already open, tell me and I will turn this into an update that names both.

## What I need from you
1. **Read-only, now:** the host's current ddp-open-states commit and whether its checkout is clean (your last note I can find says `266a754e`, 12-11 04:01 UTC), and that no state's run is in flight that reads the manifest in the next minutes (the pull does not restart anything, but say what is running).
2. **After Ramon's own go naming this pull:** the trial first (what a fast-forward from the host commit to `e321e236` would change in `jurisdictions.yaml`: the expected lines are below), report the exact lines, then ONE pull to `e321e236` only if the trial shows exactly those values. Read back the host file.
3. Report; I will post `reply-verified`.

## Why
Colorado's Senate rolls print a "President" line (the Senate President's own vote). The scraper resolves it from the manifest value `co.votes.senate_president_by_session`. #725 (merge `4af9e9bc`) sets `2026A: James Coleman`; the image carries the code but the VALUE reaches the host only through a pull. Without it a Colorado re-scrape leaves 118 person votes (10 names) unresolved. Same reason for Mississippi: #728 (OPEN-1575) names the House Speaker for session `20263E`, so 2 "Mr. Speaker" votes of 2026-12-09 resolve at the next Mississippi load.

## Riders (everything between the host commit `266a754e` and `e321e236`, first-parent merges)
* **#722** `e8cea668` (OPEN-1547): `quality_check.py` runs the unique-vote-keys gate over govbot's votes (tool only).
* **#723** `662c2fba` and **#724** `8de98430` (OPEN-1559): `verify-jurisdiction --browser-pages` records the page's answer; Playwright handler fix (probe tool only).
* **#725** `4af9e9bc` (OPEN-1565): Colorado `senate_president_by_session` null -> `2026A: James Coleman` (the Colorado value) plus comment lines.
* **#727** `aef0d206` (OPEN-1568): `cloud_archiver.py` reads the published-WAF-cookie gate from the manifest (`waf.profile` cookie_provider and `fargate_safe` false) instead of `state == mi`. **Behaviour change only if another state has that WAF setting; Michigan today is the only one by my reading: please confirm in the trial that the gate still fires for Michigan.** Code, not a manifest value.
* **#728** `e321e236` (OPEN-1575): Mississippi `house_speaker_by_session` adds `'20263E': Jason White`.
* Docs and tests (`PRIMITIVES.md`, `RUNBOOK.md`, test files): no runtime effect.
**Expected `jurisdictions.yaml` diff (measured by `git diff 266a754e e321e236`, 10 changed lines, 1 file):** (1) one header comment line (adds "co, OPEN-1565"); (2) `ms` `'20263E': Jason White` (+ comment); (3) `co` `senate_president_by_session: null` replaced by the 2026A value (+4 comment lines). **No status, flag, `replica_routing`, `archive`, `embedding`, `search_refresh` or timing line of any state changes.** If the host commit is not `266a754e`, recompute and tell me; if the trial shows any other value, stop and report.

## Gates
Host clean and its commit named; `e321e236` is an ancestor of origin main (or the commit named by the PM's v186 facts note, if later: then say which riders differ); no ddp-sync job in the last 10 to 12 minutes; validator OK on the incoming manifest (OPEN-532 note: this pull changes no required field).

## Not authorized
Any other manifest value or state, a restart, a scrape (the Colorado re-scrape is my other request in ddp-sync and has its own go), routing, LegBot, a rollback, Voatz (stays OFF).

## What I check on the Mac afterwards
The host manifest value vs main (md5 or the three lines), the Coleman line present, nothing else changed.

## Draft go wording for Ramon (his own words in the prod session)
"Yes, pull the host to ddp-open-states main e321e236 (Colorado Senate President and Mississippi Speaker lines only; the trial must show exactly those values)."

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
