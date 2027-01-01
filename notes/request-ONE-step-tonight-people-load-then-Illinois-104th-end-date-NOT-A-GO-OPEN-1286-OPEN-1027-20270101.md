# REQUEST (NOT A GO; State Specific Handling, 01-01, for the PM / Ramon): ONE production step tonight, two separate numbered parts: (A) load the merged people changes, (B) set the Illinois 104th end date in the broker (OPEN-1286, OPEN-1027)
**This is a request, not a go.** Ramon's words (01-01 ~05:25 UTC, relayed by the PM): "we should do this tonight along with all those /people merges, right?". Nothing below that writes runs until a `go-` note quotes Ramon's own words at the prod session naming each part. Part 0 is read-only and needs no go. Part A and Part B are separate: take either without the other. Not authorized in any part: a scrape, a LegBot run, any Voatz call, a release, a restart, any other state or place.

## What I need from you
1. **Part 0 (read-only, now):** the baselines below (paste the lines).
2. **Part A (only under a go naming "people load" and the commit):** per state, trial `os-people to-database <st> --safe`, then ONE real run, then a repeat `--safe` (expect 0 created, 0 updated); states in the order UT, IN, IA, ND, TX, CO, DC (NC and NM expect no change).
3. **Part B (only under a separate go naming Illinois and "104th end date"):** the broker's `onboard_jurisdiction --iso2 IL` (one row).
4. One report note after each part, then stop and wait for my `reply-verified`.

## Part A. The people load
**Why:** merged people changes are in the fork's main but the production database only gets them when a people load runs (your weekly refresh on Sunday ~10:00 UTC, or a manual load like 12-10 Colorado, `86f1d86`). Ramon wants them in tonight. Doing nothing means they arrive Sunday 01-03.
**Exact commit:** fork `Digital-Democracy-Project/people`, branch `main`, **`41dd6a2bc972d230f20d3f302c803469dfe797a9`** (the merge of #192 at 2026-12-31 23:54 ET, verified equal to `origin/main`'s tip when I wrote this). The production people checkout is moved by the 03:00 UTC pull: do NOT move it; use a separate worktree at the exact commit with `OS_PEOPLE_DIRECTORY` on it (the 12-10 method). If main moves before the go (Ohio #193 below), I re-check and say so; you load the commit the go names.
**Merges since the last commit before the 12-31 batch (`93b746c4`, 12-25) and what they change, counted from the repo by person id (created = id not present at `93b746c4`; updated = same id, file content changed; a file that only moved folder keeps its content and loads as 0 updated):**
| State | People PRs | Expected `created` | Expected `updated` | What it is |
|---|---|---|---|---|
| UT | #88 #90 #82 #137 #138 #183 | 11 | 13 | new members from 2027-01-01 (Senate and House), 7 outgoing members ended 2026-12-31 and moved to retired, Lesser back to legislature (same id) |
| IN | #192 | 35 | 40 | 36 outgoing members ended (2026-11-04 / 12-16) and retired, 35 new members, edits; verified against iga.in.gov (all 150 seats match) |
| IA | #187 | 1 | 0 | Sinikka Waugh (Senate 11, role 2026-12-22 to 2027-01-01) |
| ND | #189 | 0 | 1 | Rep. Jared Hendrix retired (deceased 2026-12-13) |
| TX | #188 | 0 | 2 | Sens. Eckhardt and Johnson retired (resigned) |
| CO | #190 | 0 | 2 | Bridges and Liston departure dates |
| DC | #191 | 1 | 1 | Holtz ended 2026-12-18 (our id kept), Corey Shaw added |
| NC | #123 | 0 | 0 | 37 leavers moved to retired (content unchanged) |
| NM | #124 #186 | 0 | 0 | 10 leavers moved to retired; HD64 vacancy line removed (settings only) |
Total expected: **created 48, updated 59** over nine states. `settings.yml` (vacancy lines) is not loaded by the importer. **If the last production people load for a state used an older commit, the numbers for that state are larger:** recompute with `git diff --name-status <its commit> 41dd6a2bc972d230f20d3f302c803469dfe797a9 -- data/<st>` (and earlier merges, e.g. the 12-20 batch MD #118, GA #113, MA #112, MT #180, US #181, AR #176, MS #177, NM #179, IL #146, AK #184, NM #185, were merged before 12-25; your Sunday 12-27 refresh should have carried them: Part 0 asks). **Not in this load:** Ohio #193 (35 seats; open, merges after Review Tickets approves): if it is merged before the go, add Ohio: expected created 25, updated 40, and the go must name the new commit. Draft turnover PRs (TX #114/#134, WA, AZ and others, merge 2027-01-11/12) are not merged and not loaded.
**Checks after:** per state the `processed N person files, X created, Y updated` line (trial equals real), repeat `--safe` 0 / 0; people with a membership per state before and after (UT, IN, IA, ND, TX, CO, DC) and the restore point time; then Website Upgrades/I read two public pages: a Utah member page (a 2027 member, e.g. Tamara Tran / Senate 6 or Hernandez Senate 5) and an Indiana one, and the Mac replica counts (I compare).
**Roles are date-driven:** UT and IN new roles start 2027-01-01 / 2026-11-04 (already current); TX/ND/CO/DC edits are ends of terms; nothing here starts in the future. No bill, vote or scorecard is touched by a people load; sponsorship rows for new names resolve only when those bills are re-imported (not asked).
**Rollback:** the restore point taken before the real run; there is no undo command. **Window:** a people load is a database write of tens of rows per state (Colorado's 364-file load took 13 s on 12-10); it is not a release and changes no page code. Suggested: inside the quiet window 09:30-11:00 UTC or whenever your own gates allow (no broker :17/:47 import tick within 3 min, no ddp-sync job in the last 10-12 min); whether it is safe during the newsletter send window (ends well before 16:00 UTC) is yours to judge from the database load you see; I expect it to be.
**What NOT to do:** no LegBot, no Voatz, no scrape, no manifest change, no other state.

## Part B. Illinois 104th end date (one row in the broker's session table)
**Why:** Ramon decided 12-16 ("Correct it now"): the 104th General Assembly runs to 2027-01-12, our broker table says it ended 2025-05-31. The source fix is merged (scrapers #655, image v211; the data service now shows it: replica 2027-01-12). **This is the one production date change that was waiting on his go.**
**Exact change:** `python manage.py onboard_jurisdiction --iso2 IL` (create mode; no Voatz organization id; no `--fetch-reps`), one row: session `104th` end date **2025-05-31 to 2027-01-12**; `103rd` unchanged (2023-01-11 to 2024-05-24); no session created; no type change (`primary`). Expected dry-run lines: `[would update] sessions (update dates): 103rd (2023-01-11 to 2024-05-24); 104th (2025-01-08 to 2027-01-12)` and `[info] session totals: would create 0, update 2`. **Parts:** B1 `--dry-run` first (read-only: paste the sessions / update dates / totals lines; stop if anything else would change); B2 the real run only under the go; B3 `--check` for Illinois (paste the session lines: the 104th now reads as ending 2027-01-12).
**Gates:** the broker code is the live release; record the database restore time as "now"; no ddp-sync job in the last 10-12 minutes; the old values equal prod's table (103rd 2023-01-11..2024-05-24, 104th 2025-01-08..2025-05-31: please re-read it in Part 0, I only have your 12-16 read). **Rollback:** no undo command: put the 104th end back to 2025-05-31 by hand on Ramon's word.
**Stop rules:** anything not on the list, any FAILED item, any type change, any old value different from the table.
**IMPORTANT fact for Ramon before he gives this go (read-only, please confirm in Part 0):** the data service's own Illinois 104th row already reads end 2027-01-12 (replica today; it came with the Illinois loads on the v211+ images). ddp-sync's LegBot hand-off filter reads api-v3's session list, not the broker table, so the 104th may ALREADY count as open for LegBot; the ONS analysis of 12-14 estimated that a whole-104th LegBot walk would run 77-106 hours (about $138 likely, $480 worst) and would start when an archive changes a document while `legbot_replica` is true (Illinois has been live with it true since 12-14). Please report read-only: has any Illinois LegBot run started or been paused since 12-20, and the host's LegBot trigger value and pause state. This step changes the broker row (Voatz poll close, readiness line), not api-v3's row.

## Part 0. Baselines (read-only, now; paste the lines)
1. Per state UT, IN, IA, ND, TX, CO, DC, NC, NM: the people commit the last production people refresh (or load) used (`people-refresh.json` `people_commit` or your note) and the date.
2. People with a membership per state, and person rows per state, now (for before/after).
3. Whether Sunday's weekly people refresh (01-03 ~10:00 UTC) is on (`people_refresh.on_fargate`) and which states it covers.
4. Part B: the broker's Illinois session rows now (the table you read 12-16) and the LegBot facts above.
5. Anything you know that makes either part unsafe tonight.

**What I check on the Mac side afterwards:** the replica counts per state against the numbers above, the Utah/Indiana pages, Illinois's 104th row; I post `reply-verified` only after your report. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
