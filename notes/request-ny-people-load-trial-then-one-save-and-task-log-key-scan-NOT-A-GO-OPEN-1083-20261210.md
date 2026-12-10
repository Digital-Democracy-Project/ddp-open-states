# REQUEST (NOT A GO): New York PEOPLE LOAD (trial, then ONE save if the numbers match) + read-only key scan of the New York probe task log. Supersedes `request-ny-people-OPEN-1083-HOLDS-FOR-GO-20261210`. OPEN-1083 (epic OPEN-146, label pilot2-ny). 2026-12-10, Website Upgrades session

**NOT A GO. This is a request, not a go.** Nothing in Part 1 that writes runs until a `go-` note quotes Ramon's own words. The PM relays his 2026-12-10 /go pop-up answer ("Yes: people load (trial then ONE save), no key rotation (Recommended)"): that is a pre-approval of the people load ONLY (trial, then ONE save if the trial matches this note; ends 2026-12-19). It is NOT the manifest rollout (#691), NOT the first full scrape, NOT key rotation. Part 2 reads only and needs no go. Same shape as the New Hampshire pre-approval (`d6eaa6a6`: trial, then save if "created 1,400 to 1,470, updated 0, errors 0", then a repeat `--safe` reading 0 and 0) and the Vermont and Indiana loads.

## What I need from you
1. **Part 0 (read-only, now):** the baselines; paste the lines.
2. **Part 2 (read-only, now, no go needed):** scan the New York probe task log for a real key value; answer yes/no and a count (never a value, never the line).
3. **Part 1 trial, then ONE real load, only under the go that quotes Ramon's words and names the one commit below.** Then one report note and stop.
4. Do not start the manifest rollout, any scrape, or anything in "Not authorized".

## The code: ONE commit (the go names it in full)
**Recommended (A): people fork `Digital-Democracy-Project/people` commit `5290c6886265da753298288f8432d785e2954f10`** (the commit Vermont and Indiana loaded; the NY data at it is what my first request measured).
* Why not today's tip: the fork's `main` tip (committed 2026-12-10 16:48Z, read by me after) is **`123406697ed908e7b7a05dcd0c8f1674ab90119f`** (merge of #152). It contains people #84 (NY Senate district 12, Aber Kawas, term from 2027-01-01; merge `72e7b7c6`, file `Aber-Kawas-fbac1cc9-...yml`), the only NY change since `5290c688` (`git diff --name-only 5290c688 123406697 -- data/ny` prints that one file). **But `os-people lint ny` FAILS at the tip** (exit 99, 2 errors: "expected districts for ['lower','upper'], got ['upper','lower','None']": the linter files a legislature person with no ACTIVE role under "None"; Kawas's role starts 2027-01-01, so today he has none). It passes at `5290c688` (exit 0; one vacancy line, `upper-12 (until 2027-01-01)`; 15 "no active roles" warnings on municipality/executive files; harmless). The loader itself does not run the linter and handles a future-dated role (no current role, membership still written), so the tip would load; it is just not lint-clean until 2027-01-01. A lint-clean commit is the safer one to load from. (The OPEN-1273 vacancy trap still stands for the old commit: on and after 2027-01-01 its lint fails; the load happens well before that.)
* **Gate before the load:** `git -C <people checkout> diff --name-only 5290c688 <people main> -- data/ny` prints either nothing or exactly the one Kawas file above; anything else: STOP, I re-write this note. A separate worktree at the named commit must print `rev-parse HEAD` = the full 40-character commit.
* **Alternative (B), only if Ramon/PM prefer Kawas loaded now: commit `123406697ed908e7b7a05dcd0c8f1674ab90119f`.** Every number below that differs is given as "A / B". The go names ONE.

## Proof of NY's data (MEASURED by me, 2026-12-10, from `git ls-tree` and a scratch export of each commit; the dev people checkout's working tree was not touched)
| | at 5290c688 (A) | at 123406697 (B, tip) |
|---|---|---|
| `data/ny/legislature/` | 212 | 213 |
| `retired/` | 313 | 313 |
| `executive/` | 4 | 4 |
| `municipalities/` | 24 | 24 |
| **person files the load reads** | **553** | **554** |
| unique person ids (no duplicates) | 553 | 554 |
| committees (not loaded as people) | 107 | 107 |
| `os-people lint ny` | exit 0 | exit 99 (2 errors, above) |

`municipalities.yml` has 54 entries and **53 unique jurisdiction ids** (one id repeats; my first request said 27, which was wrong). Not read: whether the fork's own CI on the tip is red for the same reason.

## EXPECTED trial numbers and the acceptance band (derived from the YAML; how I counted: one `to-database` pass creates one person per person file, ids are unique, none exist in New York today)
* **created = 553 (A) / 554 (B). Acceptance band: A 550 to 556; B 551 to 557 (plus or minus 3). updated = 0. errors = 0** ("processed N person files" with N equal to created; no "went missing" line; no "no such post/organization/party" line).
* **Jurisdiction rows:** the run creates the municipality jurisdictions outside the rolled-back part, so even `--safe` writes them. Expect the whole-table `jurisdictions` total to rise by **up to 53** (Mac replica today: 0 New York place rows, 1 New York state row). More than 53 new jurisdiction rows, or any row outside `state:ny/`: STOP.
* After the REAL load (derived; not stop reasons except where Part 1 says): New York people (0a, people with at least one New York membership) **551 (A) / 552 (B)** (two retired files, Jamaal Bailey and Jenne Addie AE, carry no roles, only parties); New York role memberships **602 / 603**; whole-table `persons` **+553 / +554**; whole-table `memberships` about **+1,096 / +1,098** (roles plus party memberships); current-role classes for the state (0b) about upper 62, lower 150, executive 3 (governor, lieutenant governor, attorney general; the 10 mayors sit in place jurisdictions, not the state's). 0b is my estimate from end dates: paste it, do not stop on it.
* Mac replica today (MEASURED 12-10): New York people 0, role memberships 0, state jurisdiction rows 1, place rows 0, state organizations 4, NY bills 0; whole-table persons 21,668, memberships 49,804, jurisdictions 1,804 (these move; paste production's).

## Part 0. Read-only baselines on production (production should match the replica's zeros)
0g first: the restore marker (RDS latest restorable time if you can read it, else "now" UTC). Then:
```sql
-- 0a. New York people (members of a New York organization). Expected 0.
SELECT count(DISTINCT p.id) AS ny_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  WHERE o.jurisdiction_id LIKE 'ocd-jurisdiction/country:us/state:ny/%';
-- 0a2. New York role memberships. Expected 0.
SELECT count(*) FROM opencivicdata_membership m JOIN opencivicdata_organization o ON o.id = m.organization_id
  WHERE o.jurisdiction_id LIKE 'ocd-jurisdiction/country:us/state:ny/%';
-- 0b. current-role classes for New York. Expected: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*) FROM opencivicdata_person p
  WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:ny/government' GROUP BY 1 ORDER BY 1;
-- 0c. New York jurisdiction rows. Expected: 1 row (the state). If the state row is absent: STOP and reply.
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:ny/%' ORDER BY id;
-- 0d. New York sessions and bills. Expected: no rows (or sessions with 0 bills).
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ny/government' GROUP BY s.identifier ORDER BY 1;
-- 0e. New York's state organizations. Expected: executive 1, legislature 1, lower 1, upper 1.
SELECT o.classification, count(*) FROM opencivicdata_organization o
  WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ny/government' GROUP BY 1 ORDER BY 1;
-- 0f. whole-table totals (they move whenever another state loads).
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions;
```
0h. The people checkout: `rev-parse HEAD`, `git status -sb`, and `git cat-file -t <commit>` after the fetch (prints `commit`). **If 0a or 0a2 is not 0: STOP and reply**; the numbers here assume none.

## Part 1. People load (only under the go; ends 2026-12-19)
**Gates before any write:** the go and its one commit; the diff gate above; Part 0 matched; not within 20 minutes of Sunday 02:00 UTC (12-13) or of a nightly start (read the timing); no ddp-sync people job or people load in the last 10 minutes; nothing running for New York.
1. **Do not move the production people checkout** (no fast-forward, switch, detach or pull). Separate-worktree method of your Vermont and Indiana loads: fetch, `git cat-file -t <commit>`, a worktree `.wt-<short>/` inside the people folder excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it. Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after (identical) and `rev-parse HEAD` of the worktree (the full commit).
2. **TRIAL:** `os-people to-database ny --safe` (exits 1 on purpose; still writes the municipality jurisdictions). Paste the exact lines. **Expected: processed 553 (A) / 554 (B), created the same, updated 0, errors 0, no "went missing".**
3. **Record the restore marker** (0g) before the real load.
4. **REAL load, ONCE, only if the fresh trial reads created in the band, updated 0, errors 0 and the jurisdiction rise is at most 53:** `os-people to-database ny` (exit 0). Same expected lines; paste them.
5. **Repeat `os-people to-database ny --safe`: it must read 0 created and 0 updated.**
6. Re-run 0a, 0a2, 0b and 0f; paste them next to the expected figures. Paste HEAD and status of the production people checkout again.
7. Stop. Write `report-ny-people-loaded-OPEN-1083-<date>.md`. I verify on the Mac and post `reply-verified-ny-people-load`.

## Stop rules (report and wait; NO automatic rollback; restoring from the restore marker needs Ramon's own go)
Any error line; created outside the band; updated above 0; any person "went missing"; more than 53 new jurisdiction rows or any row outside `state:ny/`; anything touching a state other than `ny`; the state row missing; the people checkout moved; a second real load is never allowed under this go.

## Not authorized
The manifest rollout (#691); any scrape or probe (the Part 2 log read is not a probe); the first full scrape; timing entry; session rows; `replica_routing`; key rotation; any other state; `all`; a people refresh or `people_refresh`; LegBot; Voatz; a broker release; any recompute; any restart; a second real load; moving the production people checkout.

## What I check on the Mac afterwards (read-only)
New York people and memberships on the replica once it has caught up, against the report: 0a 551/552, 0a2 602/603, whole-table persons +553/+554, jurisdictions up by at most 53, all under `state:ny/`, nothing for any other state; `os-people lint ny` at the same commit (A: exit 0); `quality_check.py --structural ny` (people loaded; other gates wait for a scrape).

## PART 2 (read only; any round; no go needed): scan the New York probe task log for a key value
Ramon declined key rotation for now, so we need to know whether a real key was printed. Please read (do not copy out) the Fargate task log stream of the New York probe run **`probe-ny-20261210`** (stream prefix `dev-probe-ny-20261210-v168-100`, launched 17:54Z 2026-12-10) and, if you can read them, the earlier New York probe task logs (images v158 and v164):
1. Is there any line containing `key=` followed by a real value (the New York Senate API key)? **Answer yes or no, and the COUNT of such lines per log. NEVER paste a value, never paste the line, never paste a partial value.**
2. Paste the `scraper image:` line (names and tags only; if it carries anything else, give the image tag only).
3. If you cannot read the log group, say so; that is an answer.
Nothing else is asked of the logs; no probe is started.

Tickets: OPEN-1083 (go-live), OPEN-146 (epic). Related: OPEN-1273 (people #84).

Written by the Website Upgrades session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
