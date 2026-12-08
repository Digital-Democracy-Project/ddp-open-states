# REQUEST (NOT A GO): New Jersey people load (trial, then the real load, each under its own go). Step 1 of 3 for New Jersey. OPEN-1029 (epic OPEN-146). 2026-12-08, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming New Jersey. Part 0 is read-only and needs no go. **The trial (Part A) and the real load (Part A commit) are two separate gos**: a go for the trial is not a go for the real load.

## What I need from you
1. **Part 0, read-only, now:** the baselines below, including the whole-table totals (paste the lines).
2. **Part A trial, only under a go that names New Jersey and "trial":** `os-people to-database nj --safe` at the exact commit below; report the exact lines; do not do the real load.
3. **Part A commit, only under a separate go that names New Jersey, "Part A commit" and the commit:** `os-people to-database nj`, once.
4. **After it: one report note** `report-nj-people-loaded-OPEN-1029-<date>.md`, then stop and wait for my `reply-verified-nj-people-load`.

## Order (New Jersey has three request notes; each complete on its own)
1. **This note: people load.** 2. The manifest advance (held draft PR ddp-open-states #672, `probing` to `scraping`; the four inputs `waf.profile none`, `fargate_safe true`, `diff_cleaner none`, chambers Senate / Assembly were accepted by Ramon 12-08; the PR is not merged and gets its own request and go). 3. The first scrape (own request and go). People before the scrape (ddp-sync answers 409 for a state with no legislators); the people load and the manifest advance do not depend on each other. **Nothing else is asked or authorized by this note.**

## Why (plain words)
New Jersey has no people in production (Mac replica 12-08 19:40 UTC: 0 persons, 0 memberships, 0 sessions, 0 bills, 0 city jurisdictions; the state jurisdiction row exists). The Mac half of the v159 probe (12-08) came out YELLOW only because of that: gate G (no people files loaded) and gates H and J (nothing stored to resolve) cannot pass until the people are in. The first scrape must find the legislators it matches sponsors and voters to.

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`4d6d29b9b4fe0021e18ba6b14a6cadf147034cca`** (2026-12-08 14:39 -05:00), read by me on 12-08 with `git fetch ddp`. The last commit that touched `data/nj` is `3c88e9cacc` (2026-11-03, "NJ: end Lt. Gov. Dale Caldwell's term, resigned 2026-09-25"). **`git diff --name-only <c> 4d6d29b9 -- data/nj` is empty for `8512b56b` (your production people checkout's HEAD), for `d6eaa6a6` (the worktree your Indiana and Illinois loads ran from), for `552ca6a5` and for `44f792ad`**: the New Jersey files are identical at all of them. So the go may name `4d6d29b9` (fetch, new worktree) and you may instead use the existing `.wt-d6eaa6a6` worktree if it is still there, since its `data/nj` is byte-identical; the go will say which. **Re-check before the go is written:** if main has moved, `git diff --name-only 4d6d29b9 <new main> -- data/nj` must be empty, otherwise I re-compute this note. You load the commit the go names, not a newer main.

## What I measured (scratch export of the people fork at `4d6d29b9`; nothing edited; no live read of any New Jersey site)
* **`os-people lint nj --ignore-role-warnings`: exit 0, no warnings printed.** The plain `os-people lint nj` also exits 0. (The lint needs the people toolchain and the `settings.yml`; I ran it from the repo's dev venv. Your host does not run it; what you can verify is in "What you can verify" below.)
* `os-people to-database` walks only `legislature/`, `executive/`, `municipalities/` and `retired/` (read in `openstates/cli/people.py`); `committees/` (50 files) and `municipalities.yml` are not person files. "processed" is the count of distinct person ids.
* Person files in `data/nj/`: **legislature 120** (Senate 40 + Assembly 80, all current), **executive 4**, **municipalities 23**, **retired 214**. **N = 361 files = 361 distinct ids**; no duplicate id; every file has at least one role.
* **Expected trial line: `processed 361 person files, 361 created, 0 updated`**, then `ran in safe mode, no changes were made`, exit 1 (as every `--safe` run ends). Roles total 417 (state 351, city 66).
* **State versus city (the Indiana lesson: count by jurisdiction, not by files).** Members of the New Jersey **state** organizations: legislature 120 + executive 4 + retired state **171** = **295** (the other **43 retired files are former city officials**). City: the 23 municipal files plus the 43 retired city files = **66 people**, in **59 city jurisdictions** (`municipalities.yml` lists exactly those 59; the Mac replica has 0 New Jersey city jurisdictions today, so the load creates them). No person has both a state and a city role.
* **Current roles at load time (today, 12-08):** upper **40**, lower **80**, executive **2** (Governor Mikie Sherrill, Attorney General Jennifer Davenport). The Lieutenant Governor file (Dale Caldwell) ended 2026-09-25 and the Secretary of State file (Tahesha Way) ended 2021-12-31, so those two are not current; the executive total is 2, not 4. (Same cut as Wisconsin's "executive 3 of 4".)
* **Same-name check on the Mac replica (counts only, no names):** none of the 361 ids exists on the replica (**0**). **9 of the 361 have a name equal (case-insensitive) to a person stored under a different id** (9 other person rows). Different ids: the load makes new rows, merges nothing, updates nothing.
* The people repo has no 2027 turnover for New Jersey yet (the legislature's term runs to January 2028; the 2026 Assembly and Senate rosters are what is loaded). A later people PR, not part of this request.

## TRAPS (read before touching the checkout)
* **Do not move the production people checkout** (no fast-forward, switch, detach or pull). Use the separate-worktree method of your 12-04 US load and your 12-08 Indiana and Illinois loads (`git -C /opt/ddp-open-states/people fetch`, `git cat-file -t <commit>` prints `commit`, a worktree `.wt-<short>/` inside the people folder excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: they must be identical. The fetch belongs to the go's scope.
* `--safe` exits 1 on purpose (the dry pass) and still writes the municipality jurisdictions (harmless, idempotent): **after the trial the 59 New Jersey city jurisdiction rows may exist with 0 people**; that is expected, not a stop reason. The real load exits 0. A repeat `--safe` after the real load must show 0 created and 0 updated.
* Only `nj`. `os-people to-database` with any other state or `all` is not authorized.
* **Do not compare the "processed" number to the 295 state members.** 361 includes the 66 city people. Compare it to 361.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. New Jersey STATE people (members of a New Jersey state organization). Mac replica 12-08: 0.
SELECT count(DISTINCT p.id) AS nj_state_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'New Jersey';
-- 0b. current-role classes for New Jersey. Mac replica 12-08: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:nj/government' GROUP BY 1 ORDER BY 1;
-- 0c. the state jurisdiction row (must exist) and the city jurisdictions. Mac replica: the state row only; 0 city rows.
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:nj/%' ORDER BY id;
-- 0d. New Jersey bills and sessions. Mac replica: no rows (no session rows).
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nj/government' GROUP BY s.identifier ORDER BY 1;
-- 0g. WHOLE-TABLE BEFORE baseline (the Indiana pass had none, so "other states unchanged" could not be shown by totals).
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions_total;
```
**Expected:** 0a = 0, 0b = no rows, 0c = the state row present (**stop and reply if it is absent**) and no `place:` rows (if some exist, say how many), 0d = no rows. Anything else: stop and say so before the trial. 0g: paste the three numbers; the Mac replica read 17,767 persons and 41,344 memberships at 12-08 19:40 UTC (it can lag RDS, so yours may differ; yours is the baseline).
0e. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0f. The people checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb`, and the fetch result (is `4d6d29b9` reachable; is `.wt-d6eaa6a6` still there).

## Part A. Trial (only under a go naming New Jersey and "trial")
**Gates:** the go names New Jersey, "trial" and the exact commit; the checkout state is as Part 0f said (production checkout not moved otherwise); nothing in flight touching New Jersey; no ddp-sync people job or people load in the last 10 to 12 minutes; not within 20 minutes of Sunday 02:00 UTC or of a nightly start (read the next starts from ddp-sync; 12-09: Mississippi and Rhode Island 02:00, Washington 02:30, USA 03:00, PA 04:00 UTC); Part 0 matched. This load touches only New Jersey rows; do not wait for another state's run. Record the restore marker (now, UTC).
1. `fetch`, prove the commit, make (or reuse) the worktree; paste HEAD and status.
2. With the container's `/opt/venv-openstates/bin/os-people`: `os-people to-database nj --safe`. **Expected: `processed 361 person files, 361 created, 0 updated`, then `ran in safe mode, no changes were made`, no "went missing" line.** Paste the exact lines.
3. **Stop and reply** (do not do the real load) if: `created` differs from 361 by more than a handful; any person is reported updated or missing; anything touches a state other than New Jersey; the state jurisdiction row is missing.
**Dry run first** is this trial: the commit part below holds.

## Part A commit (only under a SEPARATE go that names New Jersey, "Part A commit" and the commit)
**This holds until a go note quoting Ramon's own words.** The go for the trial does not cover it.
1. Gates as above, and the trial matched. Restore marker "now" UTC.
2. `os-people to-database nj` once. **Expected: 361 created, 0 updated, exit 0.** Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run Part 0a, 0b, 0c and 0g. **Expected (derived by me from the files, not from a load):**
   * **0a = 295** (120 current + 4 executive + 171 retired state members). **Not 361**: the 66 city people belong to city jurisdictions.
   * **0b = upper 40, lower 80, executive 2** (the other state members have no current role: 171 retired plus the two ended executives).
   * 0c = the state row plus **59** `place:` jurisdiction rows.
   * 0g: persons **before + 361**, memberships **before + 417** (351 state + 66 city), jurisdictions before + 59.
   * People with a membership in any New Jersey organization (state plus city): **361**.
   Say if a count differs; after the load a difference is data for me, not a stop reason.
5. Do **not** run a scrape, a refresh, `people_refresh`, or anything else. Stop and wait for my `reply-verified-nj-people-load`.

## What you can verify (and what you cannot)
I could not run the loader (no offline mode) and `os-people lint` is my side's check (exit 0 above, in the repo's dev venv). You can verify: the people checkout commit, that `data/nj` there is the same as the commit named, and the trial's output line (`processed 361 person files, 361 created, 0 updated`). If you can run `os-people lint nj --ignore-role-warnings` from the worktree, paste its exit status; if not, say so.

## Rollback
None by SQL, by design: New Jersey has 0 people today, so the "before" state is empty. The restore marker from Part 0e and the whole-table baseline 0g are the record. Removing the people again would be a new request with its own go.

## Not authorized
The trial before a go naming New Jersey and "trial"; the real load before a separate go naming New Jersey and "Part A commit"; any state other than `nj`; `all`; moving, switching, detaching or pulling the production people checkout; the manifest advance or rollout (draft PR #672 is held); any scrape or archive (the first scrape); any other state's load; a people refresh run; any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release; any recompute.

## What I check on the Mac side after your report
Replica lag first (the New Jersey rows' write time against your load time). Then: people with a New Jersey state membership 295 and with any New Jersey membership 361; memberships +417; current roles 40 / 80 / 2; the 59 city jurisdictions; the same-name people under other ids untouched (9 rows; their updated times unchanged); **0 updated**; persons of any other state touched since the load: 0; whole-table totals against your 0g; `os-people lint nj --ignore-role-warnings` against the same commit; `quality_check.py --structural nj` (people loaded; the attribution gates stay unrun until a scrape); re-run the probe's Mac half `--from-dir --import` into a throwaway database now that people exist (gates G, H, J). Then `reply-verified-nj-people-load`.

Tickets: OPEN-1029 (go-live), OPEN-146 (epic). Related: draft PR ddp-open-states #672 (manifest advance, held), BROKER scorecard rules (Ramon approved the NJ rule set 12-08).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
