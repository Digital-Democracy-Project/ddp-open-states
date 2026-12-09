# REQUEST (NOT A GO): New Jersey people re-import (14 printed names added), trial first, the real run under its own go. Must run BEFORE the New Jersey first scrape. OPEN-1029 (epic OPEN-146), OPEN-1454. 2026-12-09, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming New Jersey. Part 0 is read-only and needs no go. **The trial (Part 1) and the real run (Part 2) are two separate gos.**

## What I need from you
1. **Part 0, read-only, now:** the gates and baselines below (paste the lines).
2. **Part 1 trial, only under a go that names New Jersey, "trial" and the people commit below:** `os-people to-database nj --safe` at that exact commit; report the exact lines; do not do the real run.
3. **Part 2 real run, only under a separate go that names New Jersey, "re-import", the commit and "before the first scrape":** `os-people to-database nj`, once; then a repeat `--safe` (expect 0 and 0).
4. **After it: one report note** `report-nj-people-reimport-OPEN-1029-<date>.md`, then stop and wait for my `reply-verified-nj-people-reimport`.

## Order (New Jersey)
**1. this people re-import -> 2. manifest rollout (`update-nj-ct-in-manifest-rollout-...-20261209`, own go) -> 3. first scrape (`request-nj-first-scrape-...-20261208`, own go).** The re-import must be done before the first scrape: the scrape's sponsor and voter matching reads these names. Nothing else is asked or authorized by this note.

## What this does and why (plain words)
You loaded New Jersey's 361 people on 12-09 01:42 UTC from people `4d6d29b9` (your report `603eceb0`; my check `46f9b0be`). When I then imported the probe sample into a throwaway database, **1,525 of 12,317 New Jersey person votes (12.4%) could not be matched to a person**, against a limit of 4.7%. The cause: the legislature's vote sheets print 14 Assembly members as "Last, First" (for example "Stewart, Kenyatta") and our people files did not list that spelling as an alternate name. Ticket OPEN-1454 added those 14 printed names as `other_names` in the 14 members' files (people fork PR #148, merged by Review Tickets). With them, the same import shows **0 unresolved of 12,317**. The production people still have the old files, so they need a re-import of the same people from the fixed commit. It changes only those 14 people's alternate-name rows; nobody new is created.

## The exact people commit and branch
* Fork `Digital-Democracy-Project/people`, branch **`main`** (the branch your New Jersey load used). Tip read by me on 12-09 with `git fetch ddp`, and `git ls-remote ddp refs/heads/main` agrees: **`3fba536f29a3b5a6b1ef33bb151934164cbf185d`** (merge of PR #148; PR head `e48dfc0b`).
* `3fba536f` descends from `4d6d29b9` (the version of your New Jersey load): `git merge-base --is-ancestor 3fba536f main` true; the only commits between `4d6d29b9` and `3fba536f` are #147 and #148 (and their merges).
* **Diff `4d6d29b9..3fba536f`: 15 files.** 14 are New Jersey (`data/nj/legislature/`, 1 added line each, 14 insertions, all of the form `- name: Last, First`, nothing else); the 15th is `data/ca/municipalities/Barbara-Lee-3cbc3ca2-...yml` (PR #147, OPEN-1453, deleted; **California only, the New Jersey run does not read it**). So `git diff 4d6d29b9 3fba536f -- data/nj` has exactly those 14 files and 14 insertions.
* The 14 members (printed name added): Abdelaziz, Al; Macurdy, Andrew; Angelozzi, Anthony; Singh, Balvir; Onyema, Chigozie U.; Rodriguez, Ed; Walker, Jerry; Brennan, Katie; Stewart, Kenyatta; Wainstein, Larry; Sweeney, Marisa; Rowan, Maureen; Bhalla, Ravi S.; Kearney, Vincent M.
* You load the commit the go names, not a newer main. If main moves before the go, I re-check `git diff --name-only 3fba536f <new main> -- data/nj` and say so.

## Part 0. Gates and baselines (read-only, now; paste the lines)
0a. People checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb` (your last report: `8512b56b`, behind). **Do not move it** (no pull, switch, detach or fast-forward). Fetch is in the go's scope; `git cat-file -t 3fba536f29a3b5a6b1ef33bb151934164cbf185d` must print `commit`. Use a separate worktree `.wt-3fba536f/` inside the people folder (excluded via `.git/info/exclude`), `OS_PEOPLE_DIRECTORY` pointing at it, as in your 12-09 New Jersey load. Paste HEAD and status of the production checkout before and after: identical.
0b. Nothing in flight touching New Jersey, no ddp-sync job or people load in the last 10 to 12 minutes, and not within 20 minutes of Sunday 02:00 UTC or a nightly start (read ddp-sync's next starts).
0c. Restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0d. Baselines (read-only SQL):
```sql
SELECT count(DISTINCT m.person_id) AS nj_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE '%state:nj/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions_total;
-- the 14 members' alternate names before (expect none of the 14 printed "Last, First" spellings)
SELECT p.name, n.name AS other_name FROM opencivicdata_personname n JOIN opencivicdata_person p ON p.id = n.person_id
  WHERE n.name IN ('Abdelaziz, Al','Macurdy, Andrew','Angelozzi, Anthony','Singh, Balvir','Onyema, Chigozie U.','Rodriguez, Ed','Walker, Jerry','Brennan, Katie','Stewart, Kenyatta','Wainstein, Larry','Sweeney, Marisa','Rowan, Maureen','Bhalla, Ravi S.','Kearney, Vincent M.');
```
**Expected:** the first = 361; the totals are your baseline (12-09 after the load: persons 18,597); the third query returns **no rows**. If the third returns rows or the first is not 361, stop and say so before the trial.

## Part 1. Trial (only under a go naming New Jersey, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `3fba536f`; paste its `rev-parse HEAD` and `git diff --stat 4d6d29b9 HEAD -- data/nj` (expect 14 files, 14 insertions).
2. With `/opt/venv-openstates/bin/os-people`: **`os-people to-database nj --safe`**.
3. **Expected (derived from the loader code, see below): `processed 361 person files, 0 created, 14 updated`, then `ran in safe mode, no changes were made`, exit 1 (as every `--safe` run ends); 14 lines `updated person from .../data/nj/legislature/<one of the 14 files>`; no "went missing" line; no "removed via merge" line.** Paste every line, the 14 `updated` filenames included.
4. **Stop and reply, do not do the real run, if:** any `created` above 0; `updated` not 14 or an updated file outside those 14; any "went missing" or merge line; any error or traceback; anything touching a state other than New Jersey.

**How I derived "0 created, 14 updated" (read in openstates-core `openstates/cli/people.py` and `utils/people/to_database.py`, not guessed):** a person counts as `created` only if the id is new (all 361 exist since your 12-09 load); as `updated` if any person field changed or any sub-table (other_names, links, sources, offices, identifiers, memberships) differs from the files, and `other_names` is compared by row count first, so one added name is an update. The 14 files each add one `other_names` row, so each is one update; the other 347 files are byte-identical to the loaded version, and your repeat trial on 12-09 read 0 created, 0 updated. The recomputed `current_role` and party fields do not count as updates. "Went missing" needs a New Jersey person in the database but not in the files: none (361 = 361). I did not test it on a throwaway database; if anything differs, treat it as data and stop.

## Part 2. Real run (only under a SEPARATE go naming New Jersey, "re-import", the commit and "before the first scrape")
**This holds until a go note quoting Ramon's own words.** The trial go does not cover it.
1. Gates as in Part 0, and the trial matched. Restore marker "now" UTC.
2. `os-people to-database nj` once. **Expected: `processed 361 person files, 0 created, 14 updated`, exit 0.** Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run the Part 0d queries. **Expected:** people with a New Jersey membership **361**; persons total and memberships total **unchanged** from your Part 0 baseline (0 created); jurisdictions unchanged; the third query returns **14 rows** (one printed name each, on the right member).
5. Do **not** run a scrape, a refresh, `people_refresh`, the manifest rollout or anything else. Stop and wait for my `reply-verified-nj-people-reimport`.

## Rollback
None by SQL: only 14 people's alternate-name rows change (the old rows are replaced, the new set is a superset). Restore marker from 0c and the baselines are the record.

## Not authorized
The trial or the real run before the go described above; any state other than `nj`; `all`; California, Connecticut or Florida people (the California Barbara Lee change in the same people commit is not read by this run); moving, switching, detaching or pulling the production people checkout; the manifest rollout; any scrape or archive; any ddp-sync restart or rebuild; an image; session rows; `replica_routing`; a people refresh run; LegBot; Voatz; any recompute; any broker release.

## What I check on the Mac side after your report
Replica caught up (the 14 rows' write time against your run); New Jersey persons still 361, memberships 417, state 295, city 66; the 14 members' `other_names` present; persons of any other state touched since the run: 0; then the probe's Mac half `--from-dir --import` gate J re-run on a throwaway database: **unresolved 0 of 12,317** (was 1,525, 12.4%, limit 4.7%), and `quality_check.py --structural nj`. Then `reply-verified-nj-people-reimport`.

## Words Ramon can use as the go
Trial: **"Go: run the New Jersey people re-import trial on people commit 3fba536f29a3b5a6b1ef33bb151934164cbf185d (expect 0 created, 14 updated)."**
Real run: **"Go: run the New Jersey people re-import, trial then real, on people commit 3fba536f29a3b5a6b1ef33bb151934164cbf185d, before the New Jersey first scrape, if the trial reads 0 created and 14 updated."**

Tickets: OPEN-1029 (go-live), OPEN-1454 (the names), OPEN-146 (epic). Related: people fork PR #148.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
