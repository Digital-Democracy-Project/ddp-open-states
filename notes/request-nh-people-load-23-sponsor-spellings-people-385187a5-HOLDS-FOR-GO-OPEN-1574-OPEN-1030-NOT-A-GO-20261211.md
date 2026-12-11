# REQUEST (NOT A GO; HOLDS for Ramon's own go naming New Hampshire and the commit): ONE New Hampshire people load at people main `385187a5` carrying the 23 sponsor spellings of #161 (OPEN-1574, with OPEN-1537, blocks OPEN-1030)

From the Website Upgrades session, 2026-12-11 (the PM session handed New Hampshire's production requests to me; Broker Assistant's earlier request `f6228111` is superseded by this one, see "What changed"). **This is a request, not a go. Part 0 reads only. Parts A and B hold until a `go-` note quotes Ramon's own words from the prod agent's own session naming New Hampshire, this load and the commit.** No hostnames or secrets; counts only.

## What I need from you
1. **Part 0, read only, now:** the baselines below (paste the lines), and say **which people commit the 12-10 New Hampshire load used** (your report `5d870cb1`).
2. **Part A trial, only under a go:** `os-people to-database nh --safe` at the commit below, in a separate worktree; report the exact lines; do not do the real load.
3. **Part B, only under a go that also says "Part B":** the real load, once, if the trial matches; then a repeat `--safe`.
4. One report note, then wait for my `reply-verified`.

## What changed since `f6228111` (plain words)
* People PR #154 (34 roll-call voter spellings) was **already loaded on 12-10** (your `5d870cb1`: 34 updated). I confirmed on the Mac copy that four sample spellings (Charles R Melvin, Arnold G Davis, Erica R de Vries, James R MacKay) are present as person names.
* **New: people PR #161** (merged, `385187a5`): 23 `other_names` lines for the **bill sponsor** spellings (Daniel Innis, Suzanne Prentiss, Samuel Farrington, Kimberly Rice, Cyril Aures ...). They are NOT in the database yet (I read 0 rows for six of them on the Mac). Without them New Hampshire's sponsorship attribution stays at 519 of 7,174 = 7.2% (limit 4.7%).
* Why a people load alone is not enough: sponsors and voters are matched to people when a bill is imported. The load puts the spellings in the database; the bill re-import (my other note, same date) re-resolves the stored rows.

## Target
`Digital-Democracy-Project/people` `main` at **`385187a58d132395992662d8d7e67de5d7b68eea`** (the merge of #161). `git cat-file -t` must print `commit`. **Expected, MEASURED from the files (not from a run):** `git diff --name-only 60d6121dab7a17f302824a307201a7510e95146e 385187a5 -- data/nh` lists **exactly 23 files** and `git diff --shortstat` for `data/nh` over that range reads **`23 files changed, 23 insertions(+)`**, every one an `other_names` addition; from the 12-10 load base `d6eaa6a6` the range is 45 files, 57 insertions (34 of #154 + 23 of #161, 12 files carry both), so **whichever of those two commits the 12-10 load used, the files left to load are the 23**.
* **Expected trial and real lines: created 0, updated 23, errors 0** (if the 12-10 load used a base that did not yet hold #154 the number differs: that is why item 1 asks for the commit). **If created is not 0 or updated is not 23, STOP and report.** Repeat `--safe` after the real load: 0 created, 0 updated.
* `os-people lint nh` on the new commit: same output as clean main's (only the existing expired-vacancy line, OPEN-1256/1272).
* Only `nh`. Other states, `all`, and any other file are not authorized.

## Gates
Code is what this note says (`git rev-parse` in the separate worktree); no people load or ddp-sync job running; **record "now" as the restore point** (the host cannot read the latest restorable time); no ddp-sync restart planned within 6 hours; separate-worktree method (do not move the production people checkout).

## Part 0 baselines (read only; counts only)
```sql
-- 0a. New Hampshire people with a membership (Mac 12-11: 1,457).
SELECT count(DISTINCT p.id) FROM opencivicdata_person p JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'New Hampshire';
-- 0b. #154 spellings present (expect 4):
SELECT count(*) FROM opencivicdata_personname WHERE name IN ('Charles R Melvin','Arnold G Davis','Erica R de Vries','James R MacKay');
-- 0c. #161 spellings absent (expect 0):
SELECT count(*) FROM opencivicdata_personname WHERE name IN ('Daniel Innis','Suzanne Prentiss','Samuel Farrington','Kimberly Rice','Cyril Aures','Daniel Veilleux');
-- 0d. persons total (Mac 12-11: 22,766; must not change: updates only).
SELECT count(*) FROM opencivicdata_person;
```

## Stop rules
Stop and report on: a count not equal to the expected lines; any error line; the commit not equal to the one named; a run in flight. **Rollback:** a restore of the New Hampshire person rows from the restore point, which **needs Ramon's own go** (it is a data restore); the change itself is small and additive (names only).

## Not authorized
Any other state; `all`; a bill load or scrape (separate note); a people refresh of other states; a restart; any manifest change; anything not named above.

## What I check on the Mac afterwards (read only)
The 23 spellings present as person names; persons total unchanged (22,766); New Hampshire people with a membership unchanged (1,457); other states unchanged; Stage 3 `quality_check.py --structural nh` unchanged until the bills are imported again (voters 8.4%, sponsors 7.2%: expected, see the other note).

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
