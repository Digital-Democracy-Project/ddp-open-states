# REQUEST (NOT A GO): Montana people load of the 2027 incoming members, then a Montana re-import so 11 unresolved sponsor rows resolve. OPEN-670, OPEN-1286 (ONS session, 2026-12-08)

Nothing below runs until a `go-` note names this file **and Montana**. Part 0 is read-only and can be read now. The people load and the re-import need **separate** gos (Ramon's own go, naming Montana).

## What I need from you
1. **Now, read-only, no go needed:** Part 0 (baselines and the people-checkout state). Paste the lines.
2. **Only under Ramon's own go naming Montana and "Part A":** the Montana people load, dry run first (`--safe`). Nothing is written by the dry run. The real load runs only under a go naming "Part A commit".
3. **Only under Ramon's own go naming Montana and "Part B":** one Montana whole-session scrape through ddp-sync, so the 11 stored sponsor rows without a person get one.
4. Report each step's exact lines. Stop for my `reply-verified` between parts. Do not go to the next part on your own.

**No go is given or assumed by this note.** I have none on record for Montana people or a Montana re-import.

## Why (plain words)
Montana's 2027 session (convenes 2027-01-04) already has 115 numbered bills. 11 of the 115 sponsor rows (9.6%) name a person the database does not have yet: Trevor Walter (HB 42 to 46) and Roy Caldwell (HB 54, 55, 57 to 60). They are newly elected members, in people PR #107 ("Montana 2027 term turnover"), **MERGED 2026-12-08 05:18:03 UTC, merge commit `89b760c158cbe8f89c9df4ce31a7d45c4a820bd4`** (read from GitHub 12-08: state MERGED, base main; people `main` is exactly this commit now). The Stage 3 sponsorship gate reads 11/115 = 9.6% against a limit of 4.7%, so Montana cannot pass Stage 3 until they resolve. A people load alone does not fix the 11 rows: a sponsor is matched to a person only while a bill is imported, so the bills have to be imported again after the load.

What the merged people main holds (verified 12-08): the HD 83 fix is in. **Joe Cohenour** (`data/mt/legislature/Joe-Cohenour-c52b3f4c-ecd7-4685-9e0e-94b096c314d1.yml`, lower, district 83, start 2027-01-04) is a new person, and Jill Cohenour's HD 83 role (2025-01-06) ends 2027-01-03. **No sponsor row depends on Joe Cohenour**; he rides along in the same load.

What I read in the code (so you know what to expect):
* `os-people to-database` creates a person who has only a future-start role. The role is stored as a membership with `start_date` 2027-01-04. `current_role` stays empty (it is only set for a role active on the day of the load), so api-v3 `/people?jurisdiction=mt` (current members only) does not list them until a load on or after 2027-01-04. That is wanted and harmless: the leavers keep their seats until 2027-01-03.
* A bill import matches a sponsor by name inside the Montana legislature, **only against memberships overlapping the session's dates** (2027-01-04 to 2027-05-03): it ignores `current_role`. A future-start membership of 2027-01-04 matches; a leaver whose role ends 2027-01-03 does not; and nobody who starts in 2027 matches a 2025 bill (no mis-match in the old session).

## Ordering against the weekly cycle (read this before choosing a time)
* Montana is `status: scraping`, `people_refresh: true`, `archive.enabled: true`, `legbot_replica: false`, `replica_routing: false` in the manifest on main. Its weekly scrape starts **Sunday 02:00 UTC** (last one, 12-06: run `mt-6eead3d48942`, 199 s, archived, 0 failed, your note `reply-montana-sunday-run-and-2027-counts-read-only-OPEN-670-20261207.md`). The weekly people refresh runs later on Sunday (about 10:00 UTC).
* **If nothing is done, Sunday 2026-12-13's scrape (02:00Z) runs before that day's people refresh**, so the 11 rows stay unresolved until the Sunday after (12-20), and only if the weekly refresh actually works for Montana (see the next point).
* **Unverified:** whether the weekly people refresh runs on Fargate or locally today, and whether it has loaded Montana at all. I found no prod note that states either. Part 0e below asks you to read it. I am not relying on it.
* **Consequence for Part B:** if Part A is committed **before Sunday 12-13 02:00Z**, the normal Sunday scrape (`start_filter: false`, whole session every run) should re-import the 115 bills and resolve the rows by itself, and Part B is then not needed. Part B exists only if Ramon wants the rows resolved sooner than that Sunday. Ramon decides; I do not ask for Part B unless he says so.

## Target (name the exact commit in the go note)
people `main` at **`89b760c158cbe8f89c9df4ce31a7d45c4a820bd4`** (the merge of #107) or a later commit on main that you name. Before the load, paste `git diff --name-only <the commit you last loaded for mt> <target> -- data/mt` and the same for the whole tree (`-- data`). Expected from PR #107's file list (read 12-08: 83 files, all under `data/mt`, no other state): **31 added** (30 new people plus Joe Cohenour), **48 modified**, **4 renamed** from `data/mt/retired` to `data/mt/legislature` (Gunderson, Galloway, Rusk, K. Williams). **Anything else in the diff, or any path outside `data/mt`: say so before loading.**

## TRAPS
* **People checkout state: read it first, do not assume.** Earlier notes disagree. The 12-04 US note found `/opt/ddp-open-states/people` on branch `main` (a pull job moves it), not detached, and loaded from a separate worktree at the exact commit inside the people folder (`.wt-<sha8>/`, excluded via `.git/info/exclude`) with `OS_PEOPLE_DIRECTORY` pointing at it. The 12-08 South Carolina load found it clean at `8512b56b` (main) with no pull needed. Record `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb` before and after, and paste them. If HEAD is already the target: load from it. If not: use the worktree method at the target commit and leave the checkout untouched. **Do not switch branches, detach, or pull the production checkout** unless the go names that.
* `--safe` exits 1 by design. The real load exits 0. A repeat `--safe` afterwards must show created 0 and updated 0. (Note from SC and AK: safe mode may still write municipality rows; say if it did.)
* The four moved files keep their ids: they must print as updated, never as created, and must not print "went missing".
* **Stop rule on "went missing":** the 12-04 US load printed `401 went missing from source data, left in database unchanged` (a US-level line Ramon accepted then). For `mt` there is no reason for any: the 35 leavers stay in `data/mt/legislature` until #125 merges (2027-01-03/04). **Any "went missing" line for mt: stop and report, do not load.**
* The people lint in the people repo's CI will report "no active roles" for the future starts until 2027-01-04. `to-database` does not run the lint; ignore it here.
* The load also creates local-government jurisdictions and organizations if missing (as the Alaska and South Carolina real loads did); say what it created.

## Part 0. Read-only baseline (now; paste the lines)
0a. The unresolved sponsor rows (expected: **11 rows, 115 person rows, 115 bills**):
```sql
SELECT b.identifier, s.name, s.primary, s.person_id
FROM opencivicdata_billsponsorship s
JOIN opencivicdata_bill b ON b.id = s.bill_id
JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:mt/government'
  AND ls.identifier = '2027' AND s.entity_type = 'person' AND s.person_id IS NULL
ORDER BY 1, 2;
SELECT count(*) AS person_rows, count(*) FILTER (WHERE s.person_id IS NULL) AS unresolved, count(DISTINCT b.id) AS bills
FROM opencivicdata_billsponsorship s
JOIN opencivicdata_bill b ON b.id = s.bill_id
JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:mt/government'
  AND ls.identifier = '2027' AND s.entity_type = 'person';
```
Expected rows: Trevor Walter on HB 42, 43, 44, 45, 46; Roy Caldwell on HB 54, 55, 57, 58, 59, 60. (Mac replica 2026-12-07: 11 / 115 / 115.) Also save the `bill id` of those 11 rows (`SELECT b.id ...`, same joins, `ORDER BY 1`) and paste the count and the md5: the undo and check record.
0b. Montana people now (Mac replica 2026-12-07: 150 with a current role = 100 lower + 50 upper, plus 3 executive, 291 without one):
```sql
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:mt/government' GROUP BY 1 ORDER BY 1;
SELECT p.id, p.name FROM opencivicdata_person p
WHERE p.id IN ('ocd-person/3da2b04e-ab24-48c4-931b-f5e98000a72c','ocd-person/600cc91e-042e-4c81-918a-b3baf8047c5e','ocd-person/c52b3f4c-ecd7-4685-9e0e-94b096c314d1');
```
Expected: the last query returns **0 rows** (Caldwell, Walter and Joe Cohenour do not exist yet).
0c. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0d. The people checkout: HEAD and `git status -sb` (and `git fetch` result: is 89b760c1 reachable).
0e. **The weekly people refresh, read-only:** is `openstates_scrape.people_refresh.on_fargate` true or false in ddp-sync's live settings; when the last Sunday refresh ran (12-06) and what it printed for `mt` (created/updated lines, or "not run"); which people commit it read. If you cannot read any of this, say "not readable".

## Part A. People load (only under a go naming Montana and "Part A"; the real load only under "Part A commit")
**Gates:** the go names Montana and the target commit; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start (read ddp-sync's `openstates_scrape.timing`); no Montana task running (empty ECS cluster is enough); no ddp-sync job in the last 10 to 12 minutes; no `os-people` or people-refresh job running; Part 0 pasted. **Prefer to finish Part A's real load before Sunday 2026-12-13 02:00Z** (see the ordering section).
1. Put the target commit in place as the checkout-state trap says; paste HEAD and status.
2. **Dry run:** `os-people to-database mt --safe` (same environment and `OS_PEOPLE_DIRECTORY` as the SC load), `mt` only. Paste the summary lines. **Expected:** `created 31`; `updated` about 52 (48 modified plus the 4 moved), reconciled against the diff you pasted; no "went missing". **Stop and report** if created differs from 31 by more than a handful, anyone prints "went missing", or any state other than `mt` is touched. **Do not run the real load in this part.**
3. **Real load (only under "Part A commit"):** the same command without `--safe`, once. Then `--safe` again: created 0, updated 0.
4. Re-run 0b. Expected after: the three people exist (Walter, Caldwell, Joe Cohenour) with `current_role` empty; the Montana current-role counts are **unchanged** (100 lower, 50 upper, 3 executive) because every incoming role starts 2027-01-04.
```sql
SELECT p.name, m.start_date, m.end_date, o.classification, po.label AS district
FROM opencivicdata_person p JOIN opencivicdata_membership m ON m.person_id = p.id
JOIN opencivicdata_organization o ON o.id = m.organization_id LEFT JOIN opencivicdata_post po ON po.id = m.post_id
WHERE p.id IN ('ocd-person/3da2b04e-ab24-48c4-931b-f5e98000a72c','ocd-person/600cc91e-042e-4c81-918a-b3baf8047c5e','ocd-person/c52b3f4c-ecd7-4685-9e0e-94b096c314d1');
```
Expected: Caldwell lower, district 84, start 2027-01-04; Walter lower, district 69, start 2027-01-04; Joe Cohenour lower, district 83, start 2027-01-04. Also read Jill Cohenour's HD 83 membership: end_date 2027-01-03.
Then stop for my `reply-verified`. Rollback: none by SQL; the restore marker from 0c.

## Part B. The Montana whole-session scrape (only under a separate go naming Montana and "Part B"; after Part A is real and checked; only if Ramon wants it before Sunday)
There is no single-bill re-import tool: the people are matched when the bills are imported, and `jurisdictions.yaml` shows Montana scrapes the whole session every run (`start_filter: false`). The documented whole-session form is one trigger (SYNC-181):
`POST /ddp-sync/v1/trigger/openstates-scrape/mt?full=true` (one call, no retry, no `sessions` argument).
**Gates:** Part A done and its after-check pasted; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start; no Montana run going (a second trigger answers 409; do not retry); the scrapers image is the one the manifest names (no image change, no restart in this request). Read the task's completion record (`SCRAPE SUMMARY`) and the archive task that follows it, and say what they did (Montana's LegBot is off: no hand-off expected).
**After (you):** rerun 0a. Expected: **0 unresolved of 115** (the 115 may grow if new 2027 bills arrived: say the new totals). Stop and report if any other Montana sponsor row moved from resolved to unresolved.

## Not authorized
* The real load before a go naming Montana and "Part A commit"; Part B before its own go.
* Any state other than `mt`; `os-people` on any other state or `all`.
* Moving the 35 leavers to retired (people PR #125, waits for 2027-01-03/04, merged together with its parent date); do not touch or merge #125 content in any form.
* Any scrape other than the one trigger in Part B (the normal Sunday run is not changed by this note).
* Any restart, image, manifest or ddp-sync change; any LegBot run, trial or settings change for Montana; the broker or Voatz.
* Switching branches, detaching or pulling the production people checkout (unless the go names it); changing `on_fargate` or any people-refresh job; any people refresh run.

## Mac side (mine, after your notes)
I read your counts, then re-run Stage 3: `DATABASE_URL=<the Mac replica, port 5433> .venv/bin/python quality_check.py --structural mt`. Expected: sponsorship unresolved drops from **11/115 (9.6%)** to **0** (limit 4.7%), versions-without-stage unchanged. Then I post `reply-verified-` and say what I could not check (RDS-side lag).

## Not verified
Production state in this note comes from the Mac replica (12-07) and the prod notes up to `4655725` (12-08), not from a fresh prod read: the people checkout's current HEAD, the weekly refresh's mode and its results for Montana, and the ddp-sync timing for Montana beyond the weekly default.

Tickets: OPEN-670 (Montana go-live), OPEN-1286 (people #107 turnover, #125 leavers). Ramon's go: none given.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
