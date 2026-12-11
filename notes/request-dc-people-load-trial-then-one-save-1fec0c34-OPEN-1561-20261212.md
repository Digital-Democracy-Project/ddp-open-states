# REQUEST (NOT A GO, holds for Ramon's own go naming D.C.): D.C. people load, trial then ONE real run, at people 1fec0c34590aed3794d2a2ff22a9ae026c655d90 (Felder alias, Robert White end + move + duplicate merge, Jamal Holtz added). OPEN-1561, OPEN-1070. 2026-12-12, Research Questions session [345cd1] for the PM session

**This is a request, not a go. Ramon has given no go (he is away). Nothing below that writes runs until a `go-` note quotes Ramon's own words naming D.C.** Part 0 is read-only and needs no go. The trial (Part 1) and the real run (Part 2) are two separate gos. D.C. only. People PR #159 is merged (Review Tickets) as `1fec0c34590aed3794d2a2ff22a9ae026c655d90`, and Felder (people #158, merge `8e30a8e343`) is already in main, so one load covers everything.

**STOP-IF (the move and the merge have never run in this loader):** stop after the trial and report, do not do the real run, if White shows as CREATED, if two White records would exist afterwards (the old id `039d6153` and `07b9c384` both left as separate people), if Holtz shows as anything but one created person, or if anything outside D.C. appears. Also stop after the real run and report (do not repeat anything) if the counts after it differ from the lines below.

## What I need from you
1. **Part 0, read-only, now:** the gates and baselines below (paste the lines).
2. **Part 1 trial, only under a go naming D.C., "trial" and the people commit:** `os-people to-database dc --safe` at that exact commit. Report the exact lines. Do not do the real run.
3. **Part 2 real run, only under a separate go naming D.C., "people load" and the commit:** `os-people to-database dc` once; then a repeat `--safe` (expect 0 created, 0 updated).
4. **After it: one report note** `report-dc-people-load-OPEN-1561-<date>.md`, then stop and wait for my `reply-verified-dc-people-load`.

## What this does (plain words)
* Wendell Felder (Ward 7): adds the other name "Felder, Wendell" (people #158).
* Robert White (At-Large): his role ends 2026-11-02 (resignation effective 11 PM that night); his file moves from legislature/ to retired/; an older retired duplicate (`039d6153`, role ended 2020) is merged into his current record (`07b9c384`; the old id stays as an other identifier).
* Jamal Holtz (new person, At-Large, start 2026-11-09, party Democratic): **the party comes from a Fox 5 DC news report, not from the Council's own pages; Ramon accepted it on 2026-12-12 ("Use the Fox 5 report: Democratic").**
* No settings.yml change (no vacancy entry). D.C. only.

Replay (Mac replica, read-only, name-string match): D.C. unresolved sponsorships **40 of 2,097 (1.91%) to 0**: 38 "Felder, Wendell" (#158) and 2 "Holtz, Jamal" (#159). Voters: 215 unresolved to **13 expected**: 202 "Jamal Holtz" rows clear; the 13 left are the veto-override event B26-0614 under "Office of the Governor" (a scraper matter, not this load). A name-only match may differ from what the importer really resolves, and rows resolve only after the bills are re-imported (a separate scrape request, not asked here).

## The exact people commit
* Fork `Digital-Democracy-Project/people`, branch `main`, the merge commit of #159: **`1fec0c34590aed3794d2a2ff22a9ae026c655d90`** (PR head before merge: `7baa0b5eb9`; built on main `8e30a8e343`).
* Your last D.C. load commit: `60d6121dab7a17f302824a307201a7510e95146e` (35 created). Expected `git diff --name-status -M 60d6121dab 1fec0c34590aed3794d2a2ff22a9ae026c655d90 -- data/dc` = **4 entries**: A Holtz (legislature/), M Wendell-Felder (legislature/), R088 Robert-C-White-Jr-07b9c384 (legislature/ to retired/), D retired/Robert-White-039d6153; I ran this at the PR head. settings.yml unchanged. Re-check with `--name-only` on the merge commit; say so if anything else under data/dc changed.
* Do not move the production people checkout: use a separate worktree at the exact commit with `OS_PEOPLE_DIRECTORY` pointing at it (the D.C. 12-11 method).

## What I counted (from the files)
Person files under `data/dc` (legislature + retired + executive; committees are not person files): at your last load 35; on main now 13 + 21 + 1 = **35**; at the PR head 13 + 21 + 1 = **35** (Holtz added, the duplicate removed). **Expected trial and load line: `processed 35 person files, 1 created, 2 updated`** (created: Holtz; updated: Felder, Robert C. White Jr.), plus **one merge line** (retired `039d6153` merged into `07b9c384`; in the replica the old id has 0 sponsorships and 0 votes per my earlier read). **The merge line is NOT tested: I have not run the loader; derived from the files and the 12-11 draft.** The moving of White's file between directories under the same id has not been tested either.

## Part 0. Gates and baselines (read-only)
0a. Production people checkout `rev-parse HEAD` and `git status -sb` before and after: identical; `git cat-file -t 1fec0c34590aed3794d2a2ff22a9ae026c655d90` prints `commit`.
0b. Nothing in flight touching D.C.: no ddp-sync job or people load in the last 10 to 12 minutes; clear of the nightly starts and Sunday 02:00 UTC by 20 minutes; a manual D.C. scrape in progress counts as in flight.
0c. Restore point: the latest restorable time if readable, else "now" UTC.
0d. Baselines:
```sql
SELECT p.name FROM opencivicdata_person p WHERE p.name = 'Jamal Holtz';   -- expect 0 rows
SELECT count(*) FROM opencivicdata_person p JOIN opencivicdata_personname n ON n.person_id=p.id
 WHERE n.name='Felder, Wendell';   -- expect 0
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions_total;
SELECT count(*) FILTER (WHERE s.person_id IS NULL AND s.entity_type='person') AS unresolved,
       count(*) FILTER (WHERE s.entity_type='person') AS person_sponsorships
  FROM opencivicdata_billsponsorship s JOIN opencivicdata_bill b ON b.id=s.bill_id
  JOIN opencivicdata_legislativesession ls ON ls.id=b.legislative_session_id WHERE ls.jurisdiction_id LIKE '%district:dc%';  -- about 40 / 2097 on the Mac replica
```
If "Jamal Holtz" already exists, stop and say so before the trial.

## Part 1. Trial (only under a go naming D.C., "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `1fec0c34590aed3794d2a2ff22a9ae026c655d90`; paste `rev-parse HEAD` and the `--name-status -M` diff above.
2. With `/opt/venv-openstates/bin/os-people`: **`os-people to-database dc --safe`**.
3. **Expected: `processed 35 person files, 1 created, 2 updated`, one merge line, `ran in safe mode, no changes were made`, exit 1 as every `--safe` run ends.** The `created person` line is Holtz; the two `updated person from` lines are Felder and White; no "went missing" line (White keeps his id); no created jurisdiction or organization.
4. **Stop and reply, do not do the real run, if:** created is not 1; updated is not 2 or the files are not Felder and White; White shows as created, or his membership as removed; any "went missing" line; more or other than the one merge line; any error; anything outside D.C.

## Part 2. Real run (only under a SEPARATE go naming D.C., "people load" and the commit)
1. Gates as Part 0, restore point "now" UTC, the trial matched.
2. `os-people to-database dc` once. Expected `processed 35 person files, 1 created, 2 updated`, one merge line, exit 0. Paste the lines.
3. Repeat `--safe`: 0 created, 0 updated.
4. Re-run Part 0d: persons total up by exactly 1 (Holtz) minus 1 for the merged duplicate (so unchanged) unless the loader keeps the old row: report the real numbers; jurisdictions unchanged; "Felder, Wendell" count 1; Holtz present once with an At-Large role starting 2026-11-09; the sponsorship figures unchanged until a re-import.
5. No scrape, refresh, relink, rollout or anything else. Stop and wait for my `reply-verified-dc-people-load`.

## Timing and method notes (read-only facts from the Mac)
* **Timing:** D.C. has no `openstates_scrape.timing` entry in ddp-sync's `config/sync_schedule.yaml` on main, so it takes `defaults` (weekly, Sunday 02:00 UTC). Do not run the trial or the load between Saturday 23:00 and Sunday 03:00 UTC; also stay clear of the nightly starts (wa 02:30, usa 03:00, pa 04:00, each running for hours) and any manual D.C. run.
* **Method:** the same as the 12-11 D.C. load (report `15a295ba`): its own worktree at the exact commit, `OS_PEOPLE_DIRECTORY` pointing at it, `/opt/venv-openstates/bin/os-people`; no recipe change since.
* **Count since your last D.C. load:** `git diff --name-status -M 60d6121dab 1fec0c34 -- data/dc` shows exactly 4 entries (A Holtz, M Felder, R088 White legislature/ to retired/, D retired/Robert-White-039d6153). Person files under data/dc at `1fec0c34`: 13 legislature + 21 retired + 1 executive = 35 (35 at `60d6121dab` too). Other states changed in people between those commits (Texas and more); they are outside this request and must not be loaded.
* **Evidence on moving a file across directories:** none yet. The Texas load (request `b69130f9`, GO relay `f2923409`, Mizani moved) has no prod report on the branch as of this note. If it lands before the go, read how it handled the Mizani move first; that is the closest precedent for White.
* **Party source disclosure:** Holtz's party (Democratic) comes from a Fox 5 DC news report, not an official .gov page; the owner accepted it on 2026-12-12.
* **Not part of this load:** the 13 veto-override voters (a scraper matter); any scrape or re-import of bills (sponsors and voters resolve only after a separate, later request).

## Rollback
**A database restore to the Part 0c restore point, which needs Ramon's own go.** The loader has no undo; no SQL undo is offered.

## Not authorized
The trial or real run before the go above; any state other than `dc`; `all`; a D.C. scrape, refresh, relink, recompute or archive; moving or pulling the production people checkout; manifest rollout; ddp-sync restart or rebuild; image; routing, LegBot, Voatz, switch-on; a restore.

## What I check on the Mac side after your report
Replica caught up; Holtz one person (At-Large, 2026-11-09, Democratic); White one person with the 2026-11-02 end and the old id as an identifier; Felder has "Felder, Wendell"; no other state touched; `quality_check.py --structural dc`; then `reply-verified-dc-people-load`.

## Words Ramon can use as the go (fill in `1fec0c34590aed3794d2a2ff22a9ae026c655d90` first)
Trial: **"Go: run the D.C. people load trial on people commit 1fec0c34590aed3794d2a2ff22a9ae026c655d90 (expect 1 created, 2 updated, one merge)."**
Real run: **"Go: run the D.C. people load, trial then real, on people commit 1fec0c34590aed3794d2a2ff22a9ae026c655d90, if the trial reads 1 created, 2 updated and one merge line."**

Tickets: OPEN-1561, OPEN-1070.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
