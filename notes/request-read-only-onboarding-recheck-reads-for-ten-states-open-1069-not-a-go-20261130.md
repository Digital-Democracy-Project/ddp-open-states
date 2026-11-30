# REQUEST (read-only, not a GO): the production-host reads that Ramon's "run /onboard-state for every state" re-check needs for ten live states (OPEN-1069, 1071, 1075, 1076, 1077, 1078, OPEN-68, OPEN-570, OPEN-478, OPEN-479). Nothing is written, run or changed by this request. 2026-11-30 (Mac side, Website Upgrades session).

Ramon asked (2026-11-30, through the PM session) for `/onboard-state` to be run for each state; this session ran it for FL, WA, VA, MI, UT, AZ, MA, NC, PA and NE (AL was read on 11-29 and needs nothing new). Everything the Mac replica, the dev broker and the notes could answer is done and on each state's go-live ticket. What follows is only what needs the production host. No hostnames, no secrets; paste counts, ids, dates and the readiness lines, no document texts.

## What I need from you (numbered; every one is a read)
1. **Readiness check, read-only:** `manage.py onboard_jurisdiction --iso2 XX --check` for **MA, NC, MI, UT, AZ, FL, WA, VA, PA, NE** (one run each). Paste, per state: the session rows with their `session_type` (PA's `2023-2024S1` should read special), the people line, the **outline edition line** (BROKER-465: compare with the plan in force for January 2027) and the **"scorecard rules" line**.
2. **Scorecard checks, read-only:** for **MA, NC, UT, AZ, PA, NE**: `manage.py validate_scorecards --jurisdiction XX --all`, `manage.py validate_scorecards --bills --jurisdiction XX --all` and `manage.py reconcile_scorecards --jurisdiction XX` (your 11-29 note says the reconcile command is read-only; if either command would write anything, stop and say so). Paste the summary lines and counts only.
3. **North Carolina, a yes or no from your records:** did `refresh-extraction nc` and `recompute-diff-order nc` ever run on production for OPEN-584 (strike-line text), and when? If no record exists, say "no record"; do not run either.
4. **What is live, from your notes or the task definitions:** (a) the live scrapers image revision; does it contain Arizona's 2027-session fix (the 2026-11-18 Arizona weekly run failed because the 2027 session was missing from the scraper list) and Washington's OPEN-819/853 fix; (b) did the Fargate runs `fl-d6f35b7578d8` and `va-57782d6afa20`, resumed after the 11-29 restart, finish; (c) the last archive result for FL and WA.
5. **Washington's scorecard rule:** read the `JurisdictionEligibilityConfig` row for Washington on production (its `basis`) and its rule count. WA is not in the 11-27 vote-event migration set (FL MI VA NC MA) and the rule it uses is unrecorded.
6. **What feeds the served list:** `GET /api/jurisdictions/` on production, today, and what decides which states it returns (a table filter, a setting or an environment list; give the setting's **name** and which states it holds, never a secret). The dev broker serves 7 (AZ FL MI US UT VA WA) while `/api/jurisdictions/coverage/` lists 30 (24 live, 6 scraping); Ramon needs to know what the switch is, and which ticket owns it, before anyone says a state is "on the site".
7. **Pennsylvania and Nebraska, first post-go-live results:** the first search refresh, embedding, API smoke test and QA sweep results that include `pa` and `ne` (from ddp-sync notes or logs); paste the lines, or say "none yet".
8. **VoteBot:** is the live-states sentence (VOTEBOT-73) deployed? Name the votebot ops-handoff note if so.

## What I do with the answers
Each answer is written into the state's go-live checklist line (status, date, your note's name as evidence) and the plan; a gap becomes a ticket against the repo that owns it (one per fix, never downstream of the ETL). Nothing goes to production from this request.

## Not authorized
Any write; any `backfill_*`, `recompute-diff-order`, `refresh-extraction`, `relabel` or `--commit`, even as a dry run; any restart, scrape, release or image change; any manifest, routing, timing, session-row or served-list change; any other state; Alabama (answered 11-29). If a command in 1 or 2 turns out not to be read-only, stop and say so.

## Report back
One `reply-` note on this branch with the numbered answers (lines and counts, no texts). Replies can lag; nothing waits on this except the checklist lines it names.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
