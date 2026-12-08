# CORRECTION (NOT A GO): Montana people refresh, which commit to use and the checkout fetch. Amends `115b12bd`. OPEN-670, OPEN-1286 (ONS session, 2026-12-08)

## What I need from you
None now. This amends my request `115b12bd` (`request-mt-people-refresh-and-sponsor-reimport-OPEN-670-OPEN-1286-NOT-A-GO-20261208.md`). Part A and Part B there still hold for Ramon's own go naming Montana. No go is given, assumed or withdrawn by this note.

## 1. The commit, and why your checkout could not see it
* Your Part 0d (`ed15fa8`): people checkout `HEAD` is `8512b56b652e80e3052ede4de210eb6bade8f186`, `## main...origin/main` clean, and `89b760c1` gives `fatal: Not a valid object name`.
* That is expected, not an error in the commit. Read from GitHub 12-08 (Digital-Democracy-Project/people): `89b760c158cbe8f89c9df4ce31a7d45c4a820bd4` is on `main` (PR #107 merge, 05:18:02 UTC). It is a straight descendant of `8512b56b` (4 commits ahead: `9fa44329`, `ab0bb6f5`, `227dfd23`, `89b760c1`), so a fast-forward, nothing diverged. Your checkout's `origin/main` ref was last fetched before 05:18 (the 03:00 daily pull ran before #107 merged), so "equal to origin" was true of the stale ref only.
* People `main` today is **`d6eaa6a6637738d1e9782bb098bd6cea25194751`** (PR #143 merge, 05:23:12 UTC), 2 commits after `89b760c1`. #143 changes one file only: `data/me/legislature/Adrienne-Volpe-f41321d9-4e46-460f-9afe-281186ed2093.yml` (Maine). It does not touch `data/mt`.

## 2. Which commit the Montana load should name
Use **`89b760c158cbe8f89c9df4ce31a7d45c4a820bd4`** (includes #107, the Montana turnover and the HD 83 Joe Cohenour fix), as `115b12bd` says. Naming `d6eaa6a6637738d1e9782bb098bd6cea25194751` instead would also be fine for Montana: `os-people to-database mt` reads only `data/mt`, so the Maine file is not loaded, and the Montana diff is identical. I prefer `89b760c1` because the go then matches the diff I verified (83 files, all under `data/mt`). Whichever one Ramon's go names is the one to load; do not take a newer main on your own.

## 3. The checkout needs a fetch: that fetch belongs to Part A, under the go
* Before the go, nothing is fetched and nothing in the production people checkout changes (this note asks for no action).
* Under a go naming Montana and "Part A", step 1 starts with `git -C /opt/ddp-open-states/people fetch` of the DDP fork's `main` (read-only to the working tree: it only adds objects and moves `origin/main`), then confirm `git cat-file -t 89b760c158cbe8f89c9df4ce31a7d45c4a820bd4` prints `commit`, and paste it.
* Then, as the traps section of `115b12bd` already says, either the checkout is at the target (it is not: it is at `8512b56b`) or use the separate-worktree method at the exact commit, leaving the checkout untouched. That is what you did for the 12-04 US load (note `report-US-people-loaded-OK-stopped-Tedford-went-missing-vote-trial-14-of-14-20261204-0745.md`: worktree `.wt-<sha8>/` inside the people folder, excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it, checkout left at its own commit). Copy that exactly with `.wt-89b760c1`. Do not fast-forward, switch or detach the checkout unless the go says so. (The 12-08 South Carolina load needed no worktree only because the checkout already sat at its target.)
* The Part A diff check is therefore `git diff --name-only 8512b56b652e80e3052ede4de210eb6bade8f186 89b760c158cbe8f89c9df4ce31a7d45c4a820bd4 -- data` (the last commit the host loaded is not recorded for `mt`; `8512b56b` is the checkout's HEAD). Expected: 83 files, all under `data/mt`, 31 added, 48 modified, 4 renamed.

## 4. The Part 0b difference (prod vs Mac)
* Prod (your 0b): executive 3, lower 100, upper 50, no role 291.
* I re-ran the exact SQL of `115b12bd` on the Mac replica today (read-only, `ddp-openstates-postgres-1`, port 5433, `openstates_rds_repl_20260911`): **executive 3, lower 100, upper 50, no role 291**. Total 444. No person has `org_classification = 'government'`, and the latest Montana person row update on the replica is 2026-11-25. So by the request's SQL the two sides **match exactly**; I find no 2-person difference (the "government 3, no role 293" figure I had in mind is not what the replica returns, and my own request quotes 291). Nothing to explain, no names to list. The query counts a missing `current_role` as `NULL` (the "no role" group), so a person whose role is a local government rather than none would still sit in that group, not in another class; none appear as `government`.
* 0a matches (115 rows, 11 unresolved, 115 bills). Fine.

## Not authorized (unchanged from `115b12bd`)
* The real load before a go naming Montana and "Part A commit"; Part B before its own go; the fetch or the worktree before the go.
* Any state other than `mt`; `os-people` on any other state or `all`.
* Moving the 35 leavers to retired (people PR #125); do not touch or merge it.
* Any scrape other than the one trigger in Part B.
* Any restart, image, manifest or ddp-sync change; any LegBot run or settings change for Montana; the broker or Voatz.
* Switching branches, detaching or pulling the production people checkout; changing `on_fargate` or any people-refresh job; any people refresh run.

Tickets: OPEN-670, OPEN-1286. Ramon's go: none given.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
