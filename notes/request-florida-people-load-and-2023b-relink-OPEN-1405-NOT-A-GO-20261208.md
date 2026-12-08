# REQUEST (NOT A GO): Florida people load of people #144 and #145, then a relink of the stored blank voter rows (OPEN-1405, OPEN-1076; Votebot Upgrades; Ramon: no go given by this note)

Nothing below writes until a `go-` note names this file **and Florida** and the part. Part 0 is read-only and can be read now. Part A (people load) and Part B (relink) need **separate gos** (Ramon's own, naming Florida).

## What I need from you
1. **Now, read-only:** Part 0. Paste the lines.
2. **Only under Ramon's own go naming Florida and "Part A":** the Florida people load, dry run first (`--safe`); the real load only under "Part A commit".
3. **Part B is not requested yet.** It needs my update note naming the merged `relink-blank-voters.py` commit (a PR with the Florida cases is in progress). I list it so the whole order is in one place.
4. Stop for my `reply-verified` between parts.

## Why (plain words)
After the latest Florida load, 10 roll-call voter names matched no legislator (CodeBot alert 12-08; 2,026 blank rows). Fixes, all merged: people **#144** (merge `d9ab0089`): the aliases "Campbell, Daryl" (823 rows) and "Rayner-Goolsby" (466); people **#145** (merge `552ca6a5`): five legacy duplicate person files end-dated at 2022-11-08 so Altman, Bell, Fine, Beltran and Powell (2023B, 53 rows) stop matching two people; ddp-open-states **#664** (merge `eb28f440`): "Robinson", "Alvarez" and "Holley" accepted as unmatched (684 rows stay blank by decision). A people load fixes new imports only: an old roll call is never re-imported, so the stored blank rows need Part B.

## Target
people `main` at **`552ca6a5874d8cb084be448ab18c70738b5f8b70`** (merge of #145; it contains #144) or a later commit on main that you name. Before loading, paste `git diff --name-only <the commit you last loaded for fl> <target> -- data` ; **expected inside `data/fl` only**: the Campbell and Rayner-Goolsby files modified, and the retired Altman, Bell, Fine, Beltran and Powell files modified (7 files) plus whatever other Florida changes landed since the last load. **Anything outside `data/fl`: say so before loading.**

## Traps
* **People checkout state: read it, do not assume.** Record `git -C <people checkout> rev-parse HEAD` and `git status -sb` before and after. If HEAD is already the target, load from it; if not, use the worktree method at the exact commit and leave the checkout untouched. Do not switch branches, detach or pull the production checkout unless the go names it.
* `--safe` exits 1 by design; the real load exits 0; a repeat `--safe` afterwards must show created 0 and updated 0.
* Stop rule: **any "went missing" line for `fl`: stop and report, do not load.**
* The load may create local-government jurisdictions or organizations if missing: say what it created.

## Part 0 (read-only; paste)
0a. Blank Florida voter rows by name (Mac replica 2026-12-08: total **2,026**; Campbell, Daryl 823 (2023 175, 2024 167, 2025 228, 2025B 1, 2026 252); Rayner-Goolsby 466 (2023 458, 2023B 8); Robinson 395; Alvarez 288 (2025 146, 2025B 1, 2026 141); Altman 12, Bell 11, Fine 11, Powell 11, Beltran 8 (2023B); Holley 1):
```sql
SELECT pv.voter_name, ls.identifier, count(*)
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:fl/government' AND pv.voter_id IS NULL
  AND pv.voter_name IN ('Campbell, Daryl','Rayner-Goolsby','Robinson','Alvarez','Altman','Bell','Fine','Powell','Beltran','Holley')
GROUP BY 1, 2 ORDER BY 1, 2;
SELECT count(*) FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:fl/government' AND pv.voter_id IS NULL;
```
0b. The restore marker (RDS latest restorable time if readable, else "now" UTC). 0c. The people checkout state (HEAD, status, is the target reachable) and the people commit the weekly refresh last read for `fl`. 0d. Locks: no `fl` job running, no `os-people` job, no ddp-sync job in the last 10 to 12 minutes; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start (read `openstates_scrape.timing`).

## Part A. People load (go naming Florida and "Part A"; the real load only under "Part A commit")
1. Put the target commit in place as the trap says; paste HEAD and status.
2. **Dry run:** `os-people to-database fl --safe`, `fl` only. Paste the summary lines. **Expected:** created 0, updated about 7 plus any other Florida file changed since the last load (reconcile against the diff you pasted); no "went missing". **Stop and report** if another state is touched or created is not 0.
3. **Real load (only under "Part A commit"):** the same command without `--safe`, once; then `--safe` again: created 0, updated 0.
4. Re-run 0a: **unchanged** (the load does not touch stored rows). Then stop for my `reply-verified`. Rollback: none by SQL; the 0b marker.

## Part B (after my update note; summary only)
`relink-blank-voters.py --state fl` as a **dry run** (writes nothing), from the ddp-open-states commit I will name. Expected fill **1,342** rows (Campbell 823, Rayner-Goolsby 466, Altman 12, Bell 11, Fine 11, Powell 11, Beltran 8) and **684** left blank (Robinson 395, Alvarez 288, Holley 1). Its `--commit` needs `--list`, the scorecard gate (`validate_scorecards` and `reconcile_scorecards` before and after, a sample checked against the legislature's record) and Ramon's own go; a filled row starts counting on that legislator's scorecard.

## Not authorized (do not do)
Any write before a go note; any other state or `all`; a scrape, rescrape, restart, rebuild, release or manifest change; any change to Robinson, Alvarez or Holley rows (they stay blank by decision); the Part B commit.

## What I check on the Mac side afterwards
After Part A: the 7 people files show their new other names and end dates on the replica, the people counts for `fl` unchanged except as the diff predicts. After Part B: 0a shows 684 blank in those 10 names (2,026 minus 1,342), no row filled for Robinson, Alvarez or Holley, and a `--list` sample read by eye.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
