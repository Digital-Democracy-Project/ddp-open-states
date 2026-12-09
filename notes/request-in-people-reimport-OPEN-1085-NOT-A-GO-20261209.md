# REQUEST (NOT A GO): Indiana people re-import (5 printed names added), trial first, the real run under its own go. Must run BEFORE the Indiana manifest rollout and the first scrape. OPEN-1085 (epic OPEN-146), OPEN-1461. 2026-12-09, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Indiana. Part 0 is read-only and needs no go. **The trial (Part 1) and the real run (Part 2) are two separate gos.**

## What I need from you
1. **Part 0, read-only, now:** the gates and baselines below (paste the lines).
2. **Part 1 trial, only under a go that names Indiana, "trial" and the people commit below:** `os-people to-database in --safe` at that exact commit; report the exact lines; do not do the real run.
3. **Part 2 real run, only under a separate go that names Indiana, "re-import", the commit and "before the manifest rollout and the first scrape":** `os-people to-database in`, once; then a repeat `--safe` (expect 0 and 0).
4. **After it: one report note** `report-in-people-reimport-OPEN-1085-<date>.md`, then stop and wait for my `reply-verified-in-people-reimport`.

## Order (Indiana)
**1. this people re-import -> 2. manifest rollout (`update-in-manifest-rollout-riders-named-and-rollback-OPEN-1085-NOT-A-GO-20261208`, draft #666, own go) -> 3. first scrape (`request-in-first-scrape-OPEN-1085-NOT-A-GO-20261208`, `0226d2f1`, own go).** The re-import must be done before the first scrape: the scrape's sponsor and voter matching reads these names. Nothing else is asked or authorized by this note.

## What this does and why (plain words)
You loaded Indiana's 346 people on 12-08 (report `c5c4da8c`: `processed 346 person files, 346 created, 0 updated`, from the worktree at people `d6eaa6a6`, whose `data/in` equals `552ca6a5`'s; my check `8d6e1569`). When I then ran gate J of the probe's Mac half (`--import`) on the saved v111 sample (6,550 Indiana person votes) in a throwaway database, **61 of 6,550 (0.9%) could not be matched to a person**: that is under the 4.7% limit, but it is real. The cause: the legislature's vote sheets print two pairs of members that share a surname as "Surname, initial" (`Johnson, B` 38 votes in the House, `Jackson, L` 23 in the Senate) and our people files did not list that spelling as an alternate name. Ticket OPEN-1461 added 5 printed names as `other_names` (people fork PR #149, merged by Review Tickets; head `56e669e1`, merge `5290c688`). With them, the same import shows **0 unresolved of 6,550**. **Be exact about what was seen:** only `Johnson, B` and `Jackson, L` appeared in the sample; the other three (`Johnson, T`, `Walker, K`, `Walker, G`) are added by the same pattern (a surname shared by two members) and were **not seen** in the sample. The production people still have the old files, so they need a re-import from the fixed commit. It changes only those 5 people's alternate-name rows; nobody new is created.

## The exact people commit and branch
* Fork `Digital-Democracy-Project/people`, branch **`main`**. Tip read by me on 12-09 with `git fetch ddp` in `~/Developer/repos/ddp-open-states-dev/people` (remote `ddp` = `git@github.com:Digital-Democracy-Project/people.git`), and `git ls-remote ddp refs/heads/main` agrees: **`5290c6886265da753298288f8432d785e2954f10`** (merge of PR #149; PR head `56e669e1`). `git merge-base --is-ancestor 5290c688 ddp/main` is true (it IS the tip today).
* Your Indiana load used `d6eaa6a6` (same `data/in` as `552ca6a5`; `git diff d6eaa6a6 552ca6a5 -- data/in` is empty). **Diff `552ca6a5..5290c688 -- data/in` (and `d6eaa6a6..5290c688`, same result): 5 files, 5 insertions**, each one added line `- name: <printed name>` under `other_names`, nothing else, nothing removed: `Johnson, B` in `Blake-Johnson-5fd5f8d8-...yml`, `Johnson, T` in `Tyler-Johnson-5e19b0fa-...yml`, `Walker, K` in `Kyle-Walker-da010a7d-...yml`, `Walker, G` in `Greg-Walker-0bee6f8c-...yml`, `Jackson, L` in `La-Keisha-Jackson-6c8d86c3-...yml` (all `data/in/legislature/`). Each of the 5 names appears in exactly one file of `data/in` (my `git grep` at the tip). Files under `data/in` at the tip: legislature 150, retired 190, executive 4, municipalities 2 = **346** person files (as loaded).
* The other commits between `552ca6a5` and the tip are #147 (California, Barbara Lee, one deleted municipality file under `data/ca`), #142 (California 2027-28 seating), #120 (Iowa turnover), #148 (New Jersey, 14 lines, already re-imported 12-09 03:22) and #149. **None of them touches `data/in`** except #149 (`git diff --name-only 552ca6a5 5290c688 -- data/in` = the 5 files). The whole-repo diff also changes `settings.yml` and other states' files: **this run reads only `data/in`**. The 14 New Jersey lines are not part of the Indiana diff.
* You load the commit the go names, not a newer main. If main moves before the go, I re-check `git diff --name-only 5290c688 <new main> -- data/in` and say so.

## Part 0. Gates and baselines (read-only, now; paste the lines)
0a. People checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb`. **Do not move it** (no pull, switch, detach or fast-forward). Your 12-09 report `ca4c5edd` says its automatic `pull --ff-only` at 03:00 UTC moved it to `3fba536f`; it pulls again at 03:00 UTC daily, so **it may already be AT `5290c688`** by the time you read this (then the trial reads the same files; say which). Fetch is in the go's scope; `git cat-file -t 5290c6886265da753298288f8432d785e2954f10` must print `commit`. Use a separate worktree `.wt-5290c688/` inside the people folder (excluded via `.git/info/exclude`), `OS_PEOPLE_DIRECTORY` pointing at it, as in your 12-08 Indiana load and 12-09 New Jersey re-import. Paste HEAD and status of the production checkout before and after: identical.
0b. Nothing in flight touching Indiana, no ddp-sync job or people load in the last 10 to 12 minutes, and not within 20 minutes of Sunday 02:00 UTC or a nightly start (read ddp-sync's next starts; 12-09: WA 02:30, USA 03:00, PA 04:00 UTC).
0c. Restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0d. Baselines (read-only SQL):
```sql
SELECT count(DISTINCT m.person_id) AS in_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE '%state:in/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions_total;
-- the 5 members' alternate names before (expect none of the 5 printed spellings)
SELECT p.name, n.name AS other_name FROM opencivicdata_personname n JOIN opencivicdata_person p ON p.id = n.person_id
  WHERE n.name IN ('Johnson, B','Johnson, T','Walker, K','Walker, G','Jackson, L');
```
**Expected:** the first = **346** (your 12-08 report said 346 people with a membership, 374 memberships: 353 state + 21 city; 346 includes the 21 city mayors, state organizations alone give 325 by name); the totals are your baseline (12-09 03:24 report: persons 19,300, jurisdictions 1,770; read them fresh, other states have loaded since); the third query returns **no rows** (other states' people may share a printed name such as `Walker, G`: **if rows appear, list the person and jurisdiction of each; rows on non-Indiana persons are not a stop reason, rows on the 5 Indiana members are**). If the first is not 346, stop and say so before the trial.

## Part 1. Trial (only under a go naming Indiana, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `5290c688`; paste its `rev-parse HEAD` and `git diff --stat 552ca6a5 HEAD -- data/in` (expect 5 files, 5 insertions).
2. With `/opt/venv-openstates/bin/os-people`: **`os-people to-database in --safe`**.
3. **Expected (derived from the loader code, see below): `processed 346 person files, 0 created, 5 updated`, then `ran in safe mode, no changes were made`, exit 1 (as every `--safe` run ends); 5 lines `updated person from .../data/in/legislature/<one of the 5 files>`; no "went missing" line; no "removed via merge" line.** Paste every line, the 5 `updated` filenames included. (The `processed 346 person files` wording is the one your 12-08 Indiana report printed.)
4. **Stop and reply, do not do the real run, if:** any `created` above 0; `updated` not 5 or an updated file outside those 5; any "went missing" or merge line; any error or traceback; anything touching a state other than Indiana. If you cannot reconcile what you see with this note, the short form applies: **expected 0 created and 5 updated; anything else = stop.**

**How I derived "0 created, 5 updated"** (the same reading as the New Jersey note, which the 12-09 run then confirmed: 361 files, 0 created, 14 updated; openstates-core `openstates/cli/people.py` and `utils/people/to_database.py`): a person counts as `created` only if the id is new (all 346 exist since your 12-08 load, and the Mac replica check `8d6e1569` found all 346 ids present); as `updated` if any person field changed or any sub-table (other_names, links, sources, offices, identifiers, memberships) differs from the files, and `other_names` is compared by row count first, so one added name is an update. The 5 files each add one `other_names` row, so each is one update; the other 341 files are byte-identical to the loaded version (the diff above), and your 12-08 repeat trial read 0 created, 0 updated. The recomputed `current_role` and party fields do not count as updates. "Went missing" needs an Indiana person in the database but not in the files: none (346 = 346). I did not test it on a throwaway database; if anything differs, treat it as data and stop.

## Part 2. Real run (only under a SEPARATE go naming Indiana, "re-import", the commit and "before the manifest rollout and the first scrape")
**This holds until a go note quoting Ramon's own words.** The trial go does not cover it.
1. Gates as in Part 0, and the trial matched. Restore marker "now" UTC.
2. `os-people to-database in` once. **Expected: `processed 346 person files, 0 created, 5 updated`, exit 0.** Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run the Part 0d queries. **Expected:** people with an Indiana membership **346**; persons total and memberships total **unchanged** from your Part 0 baseline (0 created); jurisdictions unchanged; the third query returns **5 rows on the 5 Indiana members** (plus any non-Indiana rows you listed in Part 0).
5. Do **not** run a scrape, a refresh, `people_refresh`, the manifest rollout or anything else. Stop and wait for my `reply-verified-in-people-reimport`.

## Rollback
None by SQL: only 5 people's alternate-name rows change (the old rows are replaced, the new set is a superset). Restore marker from 0c and the baselines are the record.

## Not authorized
The trial or the real run before the go described above; any state other than `in`; `all`; California, Connecticut or New Jersey people (the 14 New Jersey lines and the California changes in the same repository are not read by this run); moving, switching, detaching or pulling the production people checkout; the manifest rollout (draft #666); any scrape or archive; any ddp-sync restart or rebuild; an image; session rows; `replica_routing`; a people refresh run; LegBot; Voatz; any recompute; any broker release.

## What I check on the Mac side after your report
Replica caught up (the 5 persons' `updated_at` against your run); Indiana persons still **346**, memberships **374**; the 5 printed names present on **5 distinct Indiana persons**; only those 5 Indiana persons updated since the run and no person of any other state; `quality_check.py --structural in` (Stage 3: people loaded); then the probe's Mac half `--from-dir --import` gate J re-run on a throwaway database with the saved v111 sample: **unresolved 0 of 6,550** (was 61, 0.9%, limit 4.7%). Then `reply-verified-in-people-reimport`.

## Words Ramon can use as the go
Trial: **"Go: run the Indiana people re-import trial on people commit 5290c6886265da753298288f8432d785e2954f10 (expect 0 created, 5 updated)."**
Real run: **"Go: run the Indiana people re-import, trial then real, on people commit 5290c6886265da753298288f8432d785e2954f10, before the Indiana manifest rollout and the first scrape, if the trial reads 0 created and 5 updated."**

Tickets: OPEN-1085 (go-live), OPEN-1461 (the names), OPEN-146 (epic). Related: people fork PR #149.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
