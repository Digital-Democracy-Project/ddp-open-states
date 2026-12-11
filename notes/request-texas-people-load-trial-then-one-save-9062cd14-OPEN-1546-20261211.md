# REQUEST (NOT A GO): Texas people load, 14 new members and 1 moved (Mizani), trial first, then ONE real run, at people 9062cd14. OPEN-1546, OPEN-1550, OPEN-1024. 2026-12-11, Research Questions session [345cd1] for the PM session

**This is a request, not a go. Ramon has given no go. Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Texas.** Part 0 is read-only and needs no go. The trial (Part 1) and the real run (Part 2) are two separate gos. Texas only.

## What I need from you
1. **Part 0, read-only, now:** the gates and baselines below (paste the lines).
2. **Part 1 trial, only under a go naming Texas, "trial" and the people commit below:** `os-people to-database tx --safe` at that exact commit. Report the exact lines. Do not do the real run.
3. **Part 2 real run, only under a separate go naming Texas, "people load" and the commit:** `os-people to-database tx`, once; then a repeat `--safe` (expect 0 created, 0 updated).
4. **After it: one report note** `report-tx-people-load-OPEN-1546-<date>.md`, then stop and wait for my `reply-verified-tx-people-load`.

## What this does and why (plain words)
Texas's 90R bills print the names of 15 House members who have no (or an incomplete) people record, so their sponsorship rows stay unresolved (350 of 6,131 person sponsorships = 5.71% on the Mac replica; limit 4.7%). People PR #156 (merged) adds them:
* 13 new people (Sethi, Lopez-Resendez, Salinas, Wooten, Herbert, Spencer, Ezeonu, Breaux, Childs, Jimenez, McGee, Carraway, Castellano), each with a House role starting **2027-01-12**.
* Oziel Ochoa Jr. (HD 37): a new person (the PR adds his file; no earlier Texas file has his id or first name; Omar Ochoa in `municipalities` is a different person), with the printed form "Ochoa, Jr." as an other name.
* Armin Mizani (HD 98): his file moves from `data/tx/municipalities` to `data/tx/legislature`, **same id**; his Keller mayor role stays; an HD 98 role starting 2027-01-12 and his party are added. This is an update of an existing person, not a new one.

**Replay band (Website Upgrades' name-match replay of the importer's rules over all 6,131 Texas sponsorship rows on the Mac replica; I have NOT reproduced it):** unresolved sponsors **350 (5.71%) to 217 (3.54%)** with #156 alone. Ceiling 4.7%. Rows of those names only resolve after the bills are re-imported (a separate scrape request, not asked here).

**Call-out, future-dated roles:** every new role starts 2027-01-12. Loading now only adds future-dated roles; nobody is a current member before that date. Plain (unpinned) upstream `os-people lint` fails files that start in the future; the pinned fork core prints "pending: starts 2027-01-12" lines and exits 0 (Website Upgrades measured). The load command does not run the linter, so this does not affect the load.

## The exact people commit
* Fork `Digital-Democracy-Project/people`, branch `main`, the merge commit of #156: **`9062cd148393bf85dc8f71b97620c24a4ef7ea5d`** (state MERGED; I checked it is an ancestor of `origin/main` and, at 2026-12-11, equal to `origin/main`'s tip).
* `git diff --stat 123406697ed908e7b7a05dcd0c8f1674ab90119f 9062cd14 -- data/tx` (123406697e is the commit of your 12-10 Texas re-import) = **15 files changed, 193 insertions**: 14 added under `data/tx/legislature` (status A) and Mizani as a rename municipalities to legislature (R062). I read `git diff --name-status` myself: nothing else under `data/tx` changed.
* The production people checkout is moved by an automatic pull at 03:00 UTC. Do not move it yourself: use a separate worktree at the exact commit, `OS_PEOPLE_DIRECTORY` pointing at it (the Kansas and D.C. method; worktree excluded via `.git/info/exclude`). You load the commit the go names, not a newer main; if main moves before the go I re-check `git diff --name-only 9062cd14 <new main> -- data/tx` and say so.
* Not in this load: draft PRs #114 and #134 (turnover and leavers, merge 2027-01-12) and #155 (superseded by #156).

## What I counted (read-only, from `origin/main` of people at 9062cd14)
Person files under `data/tx`: legislature 193 + retired 349 + executive 4 + municipalities 49 = **595** (committees and `municipalities.yml` are not person files). At your last load commit it was 178 + 349 + 4 + 50 = 581. So 595 = 581 + 14 (Mizani's file changes directory, count unchanged). **Created = 14** (the 13 new + Ochoa Jr.); **updated = 1** (Mizani, same id). Derived from the files, not tested on a throwaway database. The recipe is the one of your 12-10 Texas re-import and 12-11 D.C. load (`/opt/venv-openstates/bin/os-people`); I found no newer change to it and no newer Texas note on this branch.

## Part 0. Gates and baselines (read-only, now; paste the lines)
0a. Production people checkout: `rev-parse HEAD` and `git status -sb` before and after: identical. `git cat-file -t 9062cd148393bf85dc8f71b97620c24a4ef7ea5d` prints `commit`.
0b. Nothing in flight touching Texas: no ddp-sync job or people load in the last 10 to 12 minutes. Avoid Sunday 02:00 UTC (Texas has no entry of its own in ddp-sync `openstates_scrape.timing`, so it falls on the `defaults`: weekly, Sunday 02:00 UTC) and the nightly starts (02:30 WA, 03:00 USA, 04:00 PA; their archive and LegBot follow); stay 20 minutes clear of each, and any manual Texas scrape in progress counts as in flight.
0c. Restore point: the database's latest restorable time if you can read it, else "now" UTC. Record it in the note.
0d. Baselines (read-only SQL, same shape as the 12-10 request):
```sql
SELECT count(DISTINCT m.person_id) AS tx_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE '%state:tx/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions_total;
-- the 14 new names must NOT exist yet (Mizani exists, as the Keller mayor)
SELECT p.name FROM opencivicdata_person p WHERE p.name IN
 ('Pooja Sethi','Samantha Lopez-Resendez','Julio Salinas','Denise Wooten','Zach Herbert','Chris Spencer',
  'Junior Ezeonu','Darlene Breaux','Staci Childs','Chris Jimenez','Sara McGee','Angie Carraway',
  'Cecilia Castellano','Oziel Ochoa Jr.','Armin Mizani');
SELECT count(*) FILTER (WHERE s.person_id IS NULL AND s.entity_type='person') AS unresolved,
       count(*) FILTER (WHERE s.entity_type='person') AS person_sponsorships
  FROM opencivicdata_billsponsorship s JOIN opencivicdata_bill b ON b.id = s.bill_id
  JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id WHERE ls.jurisdiction_id LIKE '%state:tx/%';
```
**Expected:** the third query returns only Armin Mizani; the fourth returns about 350 and 6,131 on the Mac replica (production may differ a little: it is a baseline, not a stop reason; your 12-10 production baseline was 193 of 4,039 before the 90R scrape). If any of the 14 new names already exists, stop and say so before the trial.

## Part 1. Trial (only under a go naming Texas, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `9062cd148393bf85dc8f71b97620c24a4ef7ea5d`; paste `rev-parse HEAD` and `git diff --stat 123406697e HEAD -- data/tx` (expect 15 files, 193 insertions).
2. With `/opt/venv-openstates/bin/os-people`: **`os-people to-database tx --safe`**.
3. **Expected: `processed 595 person files, 14 created, 1 updated`**, then `ran in safe mode, no changes were made`, exit 1 as every `--safe` run ends. The one `updated person from` line is `.../data/tx/legislature/Armin-Mizani-52130130-...`; 14 `created person` lines for the new members; no "went missing" line (Mizani keeps his id); no "removed via merge" line; no `created jurisdiction` / `created organization`.
4. **Stop and reply, do not do the real run, if:** `created` is not 14; `updated` is not 1 or the updated file is not Mizani's; any "went missing" or merge line; any error or traceback; anything touching a state other than Texas. **Mizani's move between directories under the same id has NEVER been run through this loader: if the trial shows him as created (not updated), or the Keller mayor membership as removed, stop.**

## Part 2. Real run (only under a SEPARATE go naming Texas, "people load" and the commit)
**This holds until a go note quoting Ramon's own words.** The trial go does not cover it.
1. Gates as in Part 0 (code is what this note says; restore point recorded "now" UTC; nothing in flight; no ddp-sync job in the last 10 to 12 minutes; clear of Sunday 02:00 UTC and the nightly starts), and the trial matched.
2. `os-people to-database tx` once. **Expected: `processed 595 person files, 14 created, 1 updated`, exit 0.** Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run the Part 0d queries. **Expected:** persons total up by exactly 14, jurisdictions total unchanged, memberships up by about 15 (14 new House roles + Mizani's HD 98 role, each future-dated; derived, report the real number), the third query returns 15 rows, the fourth unchanged.
5. Do **not** run a scrape, a refresh, `people_refresh`, a relink, the manifest rollout or anything else. Stop and wait for my `reply-verified-tx-people-load`.

## Rollback
The loader has no undo. **A database restore to the Part 0c restore point, which needs Ramon's own go** (the load creates 14 people and about 15 memberships). Nothing is rolled back without that go.

## Not authorized
The trial or the real run before the go described above; any state other than `tx`; `all`; a Texas scrape, refresh, relink, recompute or archive; moving, switching, detaching or pulling the production people checkout; the manifest rollout; any ddp-sync restart or rebuild; an image; session rows; `replica_routing`; LegBot; Voatz; any broker release; PR #114, #134 or #155 content; a restore.

## What I check on the Mac side after your report
Replica caught up; the 14 new people present, each on one House seat with start 2027-01-12; Mizani one person with the Keller mayor and the new HD 98 role; persons total up by exactly 14, no other state touched; the "Ochoa, Jr." alias resolves to exactly one person. Then the 90R sponsor replay (unresolved sponsors from 350 toward 217 once the bills are re-imported) and `quality_check.py --structural tx` (people gate OK; sponsorship gate unchanged until the bills are re-imported), then `reply-verified-tx-people-load`.

## Words Ramon can use as the go
Trial: **"Go: run the Texas people load trial on people commit 9062cd148393bf85dc8f71b97620c24a4ef7ea5d (expect 14 created, 1 updated)."**
Real run: **"Go: run the Texas people load, trial then real, on people commit 9062cd148393bf85dc8f71b97620c24a4ef7ea5d, if the trial reads 14 created and 1 updated."**

Tickets: OPEN-1546 (the people files), OPEN-1550, OPEN-1024 (Texas go-live).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
