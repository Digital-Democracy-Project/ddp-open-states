# REQUEST (NOT A GO): South Carolina people load, then ONE re-import of the 2027-2028 sponsor rows. OPEN-1697, OPEN-1691, OPEN-976. 2026-12-14, State Specific Handling

**This is a request, not a go. Every step below is NOT A GO.** Ramon has given no go. Part 0 is read-only and may run now; nothing that writes runs until a `go-` note quotes Ramon's own words naming South Carolina and the step. The people load (Step A) and the re-import (Step B) are two separate gos.

## What I need from you
Nothing now: this is a NOT A GO request; each step needs Ramon's own words naming it; the PM brings the wording to him.
1. **Do nothing that writes now.** No people load, no load, no scrape, no pull, no restart.
2. **Part 0, read-only, whenever convenient:** the gates and baselines below (paste the lines).
3. Later, only under a separate go note for each: Step A (people load, trial then real), then Step B (one re-import).

## What this does and why (plain words)
On the new 2027-2028 session (677 pre-filed House bills, run `sc-375add2d55d9`), **413 of 788 person sponsorships are unresolved (52.4%)**, against a 4.7% limit (your 12-14 read-back and my `011bd057`). The legislature now prints members as an initial plus surname ("E. Pope"), and 18 members elected in November 2026 had no people file. Four people-repo pull requests, all merged by Review Tickets, fix that in the people data:
* #165 (`e48fbbc5`): 6 printed names added as other names; #167 (`b335402c`): 31 more; #168 (`fcee11da`): 4 more (K. Jones, C. Moss, H. Davis, E. Johnson, matched by the legislature's member code). **6 + 31 + 4 = 41 other-name rows on 41 existing people.**
* #166 (`b98f0e1d`): **18 new House members** with a lower-house role starting 2026-11-09, and **18 retirements** (the 18 seat predecessors; each retired file has exactly one lower role ending 2026-11-08, and the file moves from `data/sc/legislature` to `data/sc/retired`). The 18 new files carry 15 other-name rows of their own.

A people load changes **no** stored sponsorship row. Sponsors are matched to people when a bill is imported, so the stored rows need one more import after the load (Step B). Voatz stays off; South Carolina LegBot stays off.

## The exact people commit
* Fork `Digital-Democracy-Project/people`, branch `main`, tip read by me 2026-12-14 with `git fetch origin` (origin is the fork in my checkout; I checked `git remote -v`): **`fcee11daf0f92856b3964fbaa2db49446f505238`** (the merge of #168; #165 `e48fbbc5`, #167 `b335402c` and #166 `b98f0e1d` are inside it).
* `git diff -M c574d474aeae010562c81e2208db80203c83458d fcee11da -- data/sc` (c574d474 is the people main of your last 12-11 loads) = **77 files, 411 insertions, 88 deletions: 41 modified (other names), 18 added, 18 renamed legislature to retired (role end date 2026-11-08)**. `git diff -M c574d474 fcee11da --name-only` outside `data/sc` is empty for people files of other states: nothing outside South Carolina changed since that commit (re-check this one, and if main moved before the go, run `git diff --name-only fcee11da <new main>` and say so).
* Do not move the production people checkout yourself: use a separate worktree at the exact commit with `OS_PEOPLE_DIRECTORY` pointing at it (the Texas, Kansas, Alabama method). If main moves before the go, you load the commit the go names.

## How people reach production (read from the code, so you can correct me)
* **Automatic path:** ddp-sync's daily `people_pull` (03:00 UTC, `git pull --ff-only` of the people checkout; skipped when the checkout is pinned or detached) then the weekly `people_refresh` (Sunday 10:00 UTC) imports every state whose manifest `people_refresh` is true (South Carolina is). The manifest's `on_fargate` for it is false in ddp-sync `main` (the local script in the ddp-sync container); I do not know what your host reads: say.
* **What the automatic path would mean for South Carolina:** the pull on Monday 12-15, the refresh on Sunday 12-20 at 10:00, but South Carolina's own weekly run starts **Sunday 12-20 at 02:00 UTC** (default slot; walks both sessions, about 7 h 15 min), so that run would use the OLD people and the sponsors would only resolve on the next run, Sunday 12-27. That is the do-nothing path: no action, about 13 days.
* **The by-hand path asked here:** `os-people to-database sc` at the exact commit, as for Texas, Alabama and Kansas (trial with `--safe`, then one real run, then a repeat `--safe`).

## How the stored unresolved rows get re-resolved (read from openstates-core `main`; this matters)
* Core's importer has **no skip-if-unchanged hash for a bill**. For every bill it receives, it first resolves each sponsor's person from the people table (`prepare_for_db`), then compares the stored sponsorship rows with the new ones, person id included (`items_differ`); if any differs it deletes and rewrites that bill's sponsorship rows (`_update_related`), otherwise it is a no-op. **So an unchanged bill is re-resolved, and a changed person id counts as a change.** Observed on your own runs: Kansas sponsors 66 to 50 and voters 352 to 0 after a load-only re-run; New Hampshire sponsors 17 to 0.
* **What forces the re-import** is only that the bills reach the importer again. Two ways exist; South Carolina's manifest has `start_filter: false`, so a normal run re-walks every bill, but the cheaper way is below.

## Step B choices (a decision for Ramon; ONE of them, never both)
* **B1, RECOMMENDED: one load-only re-run of the saved collection `sc-375add2d55d9`** (the method used for Kansas, New Hampshire and D.C.: `cloud_loader.py sc sc-375add2d55d9` as a task of the load task-definition family, the same arguments as the run's own load, i.e. NO `session=` argument, because the run had none). **It makes no request to the legislature's site** and takes minutes (this run's own load took about 11 minutes for both sessions). **Plainly: core's loader imports whatever is in the saved folder, not a session; the `session=` argument only names the lock. So B1 re-imports BOTH sessions (4,723 bills), the 126th as well.** I read that in `cloud_loader.py` (the comment above its import call). The 126th rows can only change where a name now matches differently; none of the 18 new members' roles overlap the 126th (they start 2026-11-09), and the retired roles still cover the 126th's dates, so I expect the 126th unchanged (see Part 3). It runs no archive, LegBot step, broker signal or scorecard signal (all off for South Carolina anyway).
  **Risk to read back:** it needs the saved files to still exist (Part 0, gate 0a); if they are gone, B1 is impossible and Ramon chooses B2 or waits for 12-27. And it is a hand-launched load: nothing in ddp-sync stops a South Carolina scheduled run from overlapping it, so it must not run near Sunday 02:00 UTC.
* **B2, FALLBACK: one session-limited scrape of 2027-2028.** Yes, it exists: ddp-sync's trigger accepts `?sessions=` (SYNC-181: a session code, then optional scraper arguments; `session=`, `start=`, `full=` refused), the pipeline turns an entry into `session=<code>` for the scraper, and the South Carolina scraper's `scrape(chamber, session)` accepts it. Pattern: `POST /trigger/openstates-scrape/sc?sessions=2027-2028` (no key shown, no `full`, no other argument). **My estimate, not measured:** the run read 4,723 bills in 26,111 s (about 5.5 s a bill), so the 677 bills of 2027-2028 are about 1 hour of collection, plus the load and the archive (the archive of this run took 121 s). Not 7 h 15 min. It reads the legislature's site again (WAF profile none; stop on the first 403 or 429), re-imports only 2027-2028 (the 126th untouched) and runs the normal follow-ups once. Costs: reads the live site, writes a run-history entry (the cadence review may count it), and it picks up anything the legislature added since. Not asked unless B1 cannot run and Ramon names it.
* **The default (no `sessions`) re-scrape**, 7 h 15 min, would re-walk both sessions with no benefit over B1: **not recommended and not asked.**

## Part 0. Gates and baselines (read-only, paste the lines)
0a. Production people checkout `rev-parse HEAD` and `git status -sb`, before and after: identical. `git cat-file -t fcee11daf0f92856b3964fbaa2db49446f505238` prints `commit` (fetch is in scope). **Saved collection:** under `working-tier/sc/sc-375add2d55d9/` does the `_manifest.json` exist (size) and how many objects; no `_import_lock` object under `working-tier/sc/`.
0b. Nothing in flight for South Carolina (no collection, load, archive or LegBot step; no run in the last 10 to 12 minutes), no people load or `people_refresh` running, no archive or follow-up in flight for any state you would overlap; not within 20 minutes of Sunday 02:00 UTC (South Carolina's own weekly start on 12-20), of the nightly starts (Washington 02:30, USA 03:00, Pennsylvania 04:00, and the hours after them), of the daily 03:00 people pull, or of the Sunday 10:00 people refresh. Report ddp-sync's next South Carolina start and whether its cadence reads weekly or nightly.
0c. Restore point: the latest restorable time if you can read it, else "now" UTC.
0d. Baselines (read-only SQL, production):
```sql
SELECT count(DISTINCT m.person_id) AS sc_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id WHERE o.jurisdiction_id LIKE '%state:sc/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_personname) AS person_names_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total;
SELECT ls.identifier,
       count(*) FILTER (WHERE s.entity_type='person') AS person_sponsorships,
       count(*) FILTER (WHERE s.entity_type='person' AND s.person_id IS NULL) AS unresolved
  FROM opencivicdata_billsponsorship s JOIN opencivicdata_bill b ON b.id = s.bill_id
  JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
  WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sc/government' AND ls.identifier IN ('2025-2026','2027-2028')
  GROUP BY 1 ORDER BY 1;
SELECT ls.identifier, count(*) AS bills FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
  WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sc/government' GROUP BY 1 ORDER BY 1 DESC LIMIT 3;
```
**Expected (Mac copy, 12-14; production should match on South Carolina):** first query **366** (it becomes 384); the third **2025-2026: 136,489 and 2,373; 2027-2028: 788 and 413**; the fourth **4,046 bills (2025-2026) and 677 (2027-2028)**. Totals are your baseline for the after read. If the third or fourth differs, stop and say so before anything.

## Step A. People load (NOT A GO; needs its own go naming South Carolina, the step and the commit)
1. Gates as in Part 0; fetch, prove the commit, make (or reuse) the worktree at `fcee11daf0f92856b3964fbaa2db49446f505238`; paste `rev-parse HEAD`.
2. **Trial: `os-people to-database sc --safe`** (report the exact lines; do not commit). **Expected (derived from the files and the loader; I did not test it on a throwaway database): `processed 408 person files, 18 created, 59 updated`** (408 = 170 legislature + 219 retired + 4 executive + 15 municipalities; it was 390 on 12-05; 59 = 41 other-name files + 18 retired files), then `ran in safe mode, no changes were made`, exit 1 as every `--safe` run ends; **no "went missing" line, no "removed via merge" line, no `created jurisdiction` / `created organization` line** (the South Carolina places exist), no `no such post` line.
3. **Stop and reply, no real run, if:** created is not 18 or updated is not 59 (a different count is data: report the lines); a "went missing" or merge line; any `no such post`; an error or traceback; anything touching another state.
4. **Real run (only under the go): `os-people to-database sc` once. Expected `processed 408 person files, 18 created, 59 updated`, exit 0;** then a repeat `--safe` must read `0 created, 0 updated`.
5. Re-run query 0d.1 and 0d.2: **expected 384 South Carolina people with a membership; persons total +18; person names total +56 (41 other names on existing people + 15 on the new ones); memberships total up by at least 18** (my derivation, not replayed). The sponsor rows (0d.3) are **unchanged by Step A**. Do not run a scrape, a refresh, `people_refresh`, a relink, the manifest rollout or anything else. Report, then wait for my `reply-verified`.

## Step B. One re-import (NOT A GO; only after Step A is done and read back; needs its own go naming South Carolina, "B1" or "B2")
1. Gates: Step A read back by me; Part 0 gates again; image line for the load task (B1) or the run (B2): report the first `scraper image:` line; its core must be `c359589b` or later (the saved run's pair); the manifest pull, image or restart are not part of this; restore point "now" UTC. Start on a weekday, outside the windows in 0b.
2. **B1:** ONE load-only run of `sc-375add2d55d9` as above. Report `LOAD RESULT` and the task's last JSON line. **B2 (only if B1 cannot run and the go names B2):** ONE `POST ...openstates-scrape/sc?sessions=2027-2028`, no retry; report the run id, the image line, the closing `openstates_pipeline: done ...` line.
3. **Stop rules:** the first error line or traceback (quote it); an image line older than the pair above; the saved files gone or the loader refusing the manifest (B1: stop; do not improvise B2 without its own go); any 403 or 429 (B2); any count of bills moving (2027-2028 other than 677 unless the legislature added bills; 2025-2026 other than 4,046); **no retry, no second run, no restore without Ramon's words.**
4. **Expected after (the author's expectation, NOT measured by a replay): 2027-2028 unresolved person sponsorships 0 of 788 or a handful** (names that match no member stay unresolved by design: two people with one name, a member not on the roster). **A share above 4.7% (about 37 rows) is a finding to report, not a reason to retry.** The 126th: bills 4,046, actions 18,548, versions 10,513, documents 10,512, sponsorships 136,564, vote events 2,054 unchanged; **unresolved 2,373 of 136,489 unchanged or lower, never higher.**

## Part 3. Read-only checks to report afterwards (SQL; South Carolina only)
Use my read-back checklist queries (`notes-for-ramon/south-carolina-2027-first-run-readback-checklist-OPEN-1691-20261214.md`, Q0, Q1, Q6, Q6b, Q7, Q7b, Q8) with these two additions:
```sql
-- the 127th unresolved share, with the names that stay unresolved (expect 0 of 788 or near it)
SELECT count(*) FILTER (WHERE a.person_id IS NULL) AS unresolved, count(*) AS person_sponsorships
  FROM opencivicdata_billsponsorship a JOIN opencivicdata_bill b ON b.id = a.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sc/government' AND s.identifier = '2027-2028' AND a.entity_type = 'person';
-- the TAYLOR / FORD role-window caveat: which stored person each bare 'Taylor' and 'Ford' resolved to
SELECT s.identifier, a.name AS printed, p.name AS stored_person, p.id, count(*) AS rows
  FROM opencivicdata_billsponsorship a JOIN opencivicdata_bill b ON b.id = a.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  LEFT JOIN opencivicdata_person p ON p.id = a.person_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sc/government' AND a.entity_type = 'person'
    AND a.name IN ('Taylor','Ford') GROUP BY 1,2,3,4 ORDER BY 1,2,3;
```
**The Taylor and Ford caveat in words:** bare "Taylor" and "Ford" each match two people in the data (a new member and a retired one: Malcolm Taylor and Bill Taylor; Cynthia Ford and the retired Ford). The importer picks by role dates against the session's dates: the 127th starts 2027-01-12, the retired roles ended 2026-11-08 and the new roles began 2026-11-09, so only the new member overlaps the 127th and should be the stored person; in the 126th (2025) the new roles do not overlap, so the old behaviour stays (the 126th's 583 "Ford" rows are unresolved today). **Report the stored person of every 127th "Taylor" and "Ford" row; any row stored on a retired person is a finding to report at once.** (My reading of the importer's rule, not a replay.)
Also report: whole-table counts (bills, versions, documents, vote events), the South Carolina 126th counts from Q7, that no other state's bill or sponsorship count moved beyond its normal run, and the unresolved names list if above zero.

## Not authorized
Any other state; `all`; Voatz; LegBot (South Carolina `legbot_replica` stays false; #747 held); any manifest or ddp-sync change, pull, rollout or restart; a default re-scrape, `full=true`, or `skip_people_check`; **a second run, a retry or a restore**; a recompute; an archive step; session rows; `replica_routing`; moving, switching or pulling the production people checkout; the scheduled `people_refresh`; both B1 and B2; anything beyond the one step a go names.

## Rollback and restore point
* Record the restore point from 0c ("now" UTC if the latest restorable time is not readable) before each write.
* **Step A is additive plus end dates:** it creates 18 people, adds 56 name rows and ends 18 members' roles on 2026-11-08. Nothing is deleted. Undo = a people-repo revert of #165 to #168 and a reload at `c574d474` (the retired roles lose their end dates again; the 18 new people would stay in the database, unused: "went missing from source data, left in database unchanged"). No SQL needed.
* **Step B rewrites only sponsorship (and vote) rows whose person link changes:** the stored names are untouched, so no backup of the 126th is needed; undo = the same load again after a people revert. The restore point and the Part 0 baselines are the record.

## What I check on the Mac side after your report
Replica caught up (newest South Carolina bill update against your run time); the Part 3 queries; `quality_check.py --structural sc` (expect 5 of 5, attribution well under 4.7%); then `reply-verified-sc-people-and-reimport` (not a go).

## Suggested pop-up wording for Ramon (plain words; Voatz stays off)
**Step A, the people load.** "South Carolina's member list is out of date: the 18 new House members elected in November are missing and 41 members' printed names are not recorded, so 413 of the 788 sponsors on the new 2027-2028 bills show as unlinked. Step A loads the corrected member list (people repo commit fcee11da) into production: it adds 18 people and their names and marks the 18 members who left as ended on 2026-11-08. It changes no bill. Risk: low; it only adds, and a wrong entry would show on a member's page. Way back: reload the earlier list; nothing is deleted. Voatz stays off. Do you approve Step A, trial first and then the real load?" (Recommended)
**Step B, the re-import.** "After Step A, one re-import of the bills already saved from the 12-14 run, so the sponsors link to the right members. It reads nothing from the legislature's website and takes minutes. It also re-checks the older 2025-2026 bills, which I expect not to change. Risk: low; it only rewrites which member a sponsor row points to. If the saved files are gone it stops and asks you. Way back: reload after reverting the member list. Voatz stays off; LegBot stays off. Do you approve Step B, as ONE re-import of the saved run, after Step A?" (Recommended). If the saved files are gone, the alternative is **one hour-long re-read of only the 2027-2028 bills from the legislature's site**, its own question.

Tickets: OPEN-1697 (this fix), OPEN-1691 (first-run read-back), OPEN-976 (South Carolina go-live), epic OPEN-146. People PRs #165, #166, #167, #168 (people main `fcee11da`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
