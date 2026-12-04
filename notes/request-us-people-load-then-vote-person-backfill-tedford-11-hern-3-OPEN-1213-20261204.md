# REQUEST (NOT A GO): production US people load, then `vote-person-backfill` for "Tedford" (11 votes) and "Hern (R-OK)" (3 votes). OPEN-1213 criterion (c) (Research Questions session, 2026-12-04)

**This is a request, not a go. Nothing below runs until a `go-` note names this file** (the PM writes it after Ramon's own answer; the dry run and the commit need **separate** go notes; Part A needs its own). Part 0 is read-only and can be read now.

## What I need from you
1. **Now, read-only:** Part 0.
2. **Only under a go naming this file ("Part A"):** the US people load (and the Oklahoma load, Part A2).
3. **Only under a go naming "Part B dry run":** the dry run of `vote-person-backfill`, then report.
4. **Only under a SECOND go naming "commit" and the count:** Part C.

## Why (plain words)
The #automation-errors alert after the 2026-12-03 22:08 EST load: "US roll-call voter names that match no legislator after this load: 'Hern (R-OK)': 3 votes in 119 (new); 'Tedford': 11 votes in 119." Both are **people-file gaps that are fixed in the people repo but not yet in production's database**:
* **Tedford** (Mark Tedford, US House OK-1, sworn in 2026-11-30, bioguide T000493): the production database still holds his OLD file (Oklahoma state role only). people PR #70 (merged `6dfa2257521e7c17e6f6fe4bb8f246ea0f6f9429`) moved his file to `data/us/legislature/` with the US role (2026-11-30 to 2027-01-03) and the bioguide id, and ended his Oklahoma role 2026-11-17.
* **Hern** (Kevin Hern, US Senate OK from 2026-11-30): his Senate role was added by #70; his Senate roll-call votes carry his **LIS member id S442** (read from the Senate's own roll-call file, vote 293 of 2026-12-03), which his file lacked. people PR #95 adds `lis S442` (**not merged when this was written**: see Target).
The existing tool `backfill-vote-person-resolution.py` (US only, `vote-person-backfill` trigger) fills blank US votes by **bioguide/lis identifier** (never by name; never touches a row that already has a voter). It cannot fill these until the people load has put the identifiers and roles in the database.

## Target (name the exact commit in the go note)
people `ddp/main` **at or after the merge commit of #95** (and including #70 `6dfa2257`, #94 `b287ec35` (Wahab/Blair term ends), #92 `16166d46` (Arizona end dates), #91 (Iowa), #86, #87, #85, #84 as they merge: they only touch other states). I will write the commit into the go note. Before the load, list `git diff --name-only <the commit you last loaded for us>..<target> -- data/us data/ok` and **paste it**: the expected US changes are Tedford (moved from data/ok), Hern (roles + lis), Armstrong (retired, end 2026-11-30), Wahab and Blair (end 2027-01-03); the expected OK changes are Tedford's removal from data/ok, **Sheila Dills** (HD69, moved from retired, role from 2026-11-17) and **Kristina Gabriel** (HD77, new). Anything else in the diff: say so before loading.

## TRAPS (read before touching the checkout)
* **The production people checkout is DETACHED at `71a80d50`** (the SD Nelson load, people #74, and the DE/WV loads that followed at that commit). It is also why last night's **people-pull job broke** (the 22:00 EST alert; the SSH session is on it). **Do not re-attach it, `git pull`, or switch branches on your own in this request.** To load the target commit use the same mechanism the earlier loads used (`git checkout --detach <commit>`, or the same fetch-and-checkout step you used for 71a80d50): it leaves the checkout detached at the new commit, which keeps the people-pull job broken exactly as it is now; that is **known and wanted** until the SSH session decides how to fix it. **Record `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb` before and after, and paste them.** I am NOT asking you to re-attach it; if you think a re-attach is required for the load, stop and say why.
* **Load order:** `us` FIRST (Tedford's person row must get the US role and the bioguide identifier), THEN `ok`. Tedford's file moved from data/ok to data/us in the same change: if the **ok** load prints Tedford as missing/"went missing" or tries to retire him, **stop and report** (do not accept it).
* `--safe` exits 1 by design (it is the dry pass); the real load exits 0; a repeat `--safe` must show 0 created / 0 updated (your own pattern in the DE/WV report).
* The US files are "looser" validated (upstream unitedstates data): a US load touches many people if the last US load was long ago: that is why the file list above is required first.

## Part 0. Read-only baseline on production (now; paste the lines)
0a. The unresolved US rows by voter name (shows what the backfill would see and the alert's numbers):
```sql
SELECT pv.voter_name, pv.note, count(*) AS blank_rows, min(ve.start_date) AS first_vote, max(ve.start_date) AS last_vote
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/government'
  AND pv.voter_id IS NULL
GROUP BY 1, 2 ORDER BY 3 DESC;
```
Expected: **Tedford 11** (note `T000493`) and **Hern 3** (note `S442`, name `Hern (R-OK)`); anything else (for example Waltz if the OPEN-886 backfill has not run, or other names): list it **before Part B**.
0b. Who Tedford and Hern are in the database now: `SELECT p.id, p.name, p.current_role IS NOT NULL AS has_current_role FROM opencivicdata_person p WHERE p.id IN ('ocd-person/6cac2a71-37ce-41be-8e9a-059f7a8667c5', 'ocd-person/139e15e1-4a50-5126-ad7a-b462c44f00e0');` and their identifiers: `SELECT person_id, scheme, identifier FROM opencivicdata_personidentifier WHERE person_id IN (...) AND scheme IN ('bioguide','lis');` Expected now: Tedford without `bioguide T000493`; Hern with `bioguide H001082` and **no** `lis`.
0c. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0d. The people checkout state (HEAD and `git status -sb`) as in the trap above.

## Part A. People load (only under a go naming "Part A")
**Gates:** not Sunday from 02:00 UTC, not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC), no US scrape/archive/LegBot task running, no people load or ddp-sync job in the last 10 minutes, the target commit named in the go note.
1. Check out the target commit (detached, as in the trap) and paste the HEAD/status.
2. **A1, `us`:** with the container's `/opt/venv-openstates/bin/os-people`: `--safe` first, then real, `us` only. **Expected:** `created 0`; `updated` = the people in the US diff above (about 5: Tedford, Hern, Armstrong, Wahab, Blair; more only if the diff you pasted lists more). **Stop and report** at any "went missing"/retirement line for a person who is not Armstrong, or any state other than `us`.
3. **A2, `ok`:** same procedure. **Expected:** `created 1` (Kristina Gabriel), `updated` includes Sheila Dills (moved from retired) and Tedford (his OK role end 2026-11-17: if the load updates him via the `us` file only, say what it printed); no other changes. **Stop and report** on anything else.
4. After: repeat `--safe` for both: 0 created / 0 updated. Re-run 0b: Tedford has the `bioguide T000493` identifier and a current US role; Hern has `lis S442`.

## Part B. The dry run (only under a go naming "Part B dry run"; after A)
**Gates:** as for Part A. `POST /ddp-sync/v1/trigger/vote-person-backfill?mode=dry-run` (one call, no retry). Read the task log for `Found N unresolved vote records with a usable note/identifier.` and `Dry run complete. Would resolve M records (K still unresolvable).` **Expected:** M includes the **14** rows (11 Tedford + 3 Hern); M can be larger only if 0a listed other names with identifiers (say so). **Stop and report, do not go to Part C, if:** a row would be filled for someone other than Tedford (`ocd-person/6cac2a71-37ce-41be-8e9a-059f7a8667c5`) or Hern (`ocd-person/139e15e1-4a50-5126-ad7a-b462c44f00e0`) and 0a did not explain it; or the run errors. Save the exact ids of the rows that would change (the undo record): `SELECT pv.id FROM ... WHERE pv.voter_id IS NULL AND pv.note IN ('T000493','S442') AND ls.jurisdiction_id = 'ocd-jurisdiction/country:us/government' ORDER BY pv.id;` (same joins as 0a), paste the count and the md5 of the list.

## Part C. The commit (a SECOND go naming "commit" and the count)
**Gates:** Part B matched; the id list saved; same timing gates; the restore marker recorded. `POST /ddp-sync/v1/trigger/vote-person-backfill?mode=commit` (one call, no retry). Expected: `Done. Resolved M records (K still unresolvable); B bills marked updated.` A failed run rolls back as a whole: say so, do not retry. **After:** re-run 0a: expected 0 blank rows for Tedford and Hern; verify `SELECT count(*) FROM opencivicdata_personvote WHERE id IN (<the saved ids>) AND voter_id = '<their person id>'` equals the saved count.

## Rollback (separate go, Ramon's call)
The commit set `voter_id` on rows that were NULL. Undo: `UPDATE opencivicdata_personvote SET voter_id = NULL WHERE id = ANY(<the saved ids>) AND voter_id IN ('ocd-person/6cac2a71-37ce-41be-8e9a-059f7a8667c5','ocd-person/139e15e1-4a50-5126-ad7a-b462c44f00e0');` (the bills' `updated_at` bump stays). The people load itself is not rolled back by hand: it is re-loadable from the previous checkout commit `71a80d50` (a new request with its own go).

## Not authorized
`vote-person-backfill` in commit mode before the second go; any people load other than `us` and `ok`; any other state; any scrape, archive, restart or manifest change; **re-attaching or pulling the people checkout (the SSH session owns that)**; any change to ddp-sync's people-pull job; resolving any other voter name.

## Mac side (mine, after your notes)
I read your counts, check the bills' `updated_at`, and the next unmatched-voter alert must no longer list "Tedford" or "Hern (R-OK)"; I then post `reply-verified-`.

Tickets: OPEN-1213 (people #70 `6dfa2257`, #94 `b287ec35`, #95 pending), OPEN-886 (Waltz, same tool). Related: the 22:00 EST people-pull alert (SSH).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
