# REQUEST (NOT A GO): Arkansas people load for 3 incoming 2027 seats, trial first (OPEN-1022)

Draft 2026-12-16. NOT A GO. Nothing here is authorized until a go note quotes Ramon's own words naming Arkansas, "trial" and the commit. Relayed by the PM: Ramon said "Approve the merge and the load, trial first (Recommended)" on 2026-12-16. That is a PM relay, not an own-words note; prod to read Ramon's own words note if it posts one, and to hold until then.

## What I need from you
1. Part 0 (read-only), now: the gates and baselines below. Report the numbers.
2. Only under a go naming Arkansas, "trial" and the commit: run `os-people to-database ar --safe` once at the commit below and report the exact output lines. Do not run the real step.
3. Only under a SEPARATE go naming Arkansas, "people load" and the commit: run `os-people to-database ar` once (real run), then repeat `--safe` once more (it must read 0 created, 0 updated).
4. Post one report note with the lines and counts, then wait for my `reply-verified-arkansas-people-load`.

## What this does (plain words)
Three people who win Arkansas seats for the 96th General Assembly get their 2027 roles. Roles start 2027-01-11. Charlene Fite (House 24) returns: her file moves from `retired` to `legislature` and gains the new role. Tara Shephard (Senate 15) and Jeremy Wooldridge (Senate 21) are current House members: each gains a Senate role starting 2027-01-11, and their own House roles (79 and 1) get an end date of 2027-01-11. The current holders of House 24, Senate 15 and Senate 21 are NOT end-dated here; that is the January roster catch-up. Why: four pre-filed 2027 bills (HB 1023, SB 12, SB 2, SB 13) name these members as sponsors and 4 of 49 sponsor rows are unresolved today. A people load changes no stored sponsor, vote or bill row. Today's current-seat counts do not change, because the new roles start in the future.

## Exact commit
Fork `Digital-Democracy-Project/people`, `main`, merge commit `6a05b52cb64d853e660b36bd3f74f2a2021cd729` (PR #175, merged; head before the merge b1cb5812ccf1e9033d7b4b104774448a4220370d, base 86242576d6c41a58e0c3db7296abacdd63709c95). If main has moved since, say so; the load is pinned to this commit, not to main.
`git diff --name-status -M 86242576 6a05b52c` must show exactly three lines, all under `data/ar`: one R095 (Fite, retired to legislature) and two M (Shephard, Wooldridge). Nothing in any other state.

## Method
Separate worktree at that exact commit; `OS_PEOPLE_DIRECTORY` pointing at it; the same loader environment as the Delaware, Tennessee and New Hampshire loads; trial with `--safe`, then (separate go) the real run once, then `--safe` again. Do not move or pull the live people checkout.

## Gates before each write
* Live people checkout: `rev-parse HEAD` and `git status -sb` identical before and after.
* `git cat-file -t 6a05b52c...` prints `commit`.
* Nothing in flight for Arkansas (no scrape, load, archive or LegBot step; no run in the last 10 to 12 minutes); no people load or `people_refresh` running.
* Not within 20 minutes of Sunday 02:00 UTC, the nightly starts, the daily 03:00 people pull or the Sunday 10:00 refresh.
* Restore point: the RDS latest restorable time if readable, else "now" in UTC.

## Baselines (read-only SQL)
```sql
SELECT count(DISTINCT m.person_id) AS ar_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id WHERE o.jurisdiction_id LIKE '%state:ar/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total;
SELECT p.name, m.label, m.start_date, m.end_date FROM opencivicdata_membership m
  JOIN opencivicdata_person p ON p.id=m.person_id
 WHERE p.id IN ('ocd-person/7bf20505-b606-475f-ac90-35d723ddc15d','ocd-person/18f06e22-dd2c-4247-81c8-a40938de3ea1','ocd-person/bbb656fb-9de4-4ee7-aad5-dd713cba2e1c')
 ORDER BY 1,3;
```
Also report: the Arkansas people file count in the live checkout's last load line if you have it, and whether the three person ids above exist once each.

## Expected counts (derived from the files, NOT run)
Trial and real run: `processed 389 person files, 0 created, 3 updated`. Trial adds `ran in safe mode, no changes were made` and exits 1 (every `--safe` run does). The real run exits 0. The repeat `--safe` reads `processed 389 person files, 0 created, 0 updated`.
How derived: processed = person files in `data/ar/legislature` + `retired` + `executive` + `municipalities` = 133 + 247 + 6 + 3 = 389 at the merge commit (132 + 248 + 6 + 3 = 389 before; the Fite move keeps the total), equal to your first Arkansas load of 2026-12-03 (`389 created, 0 updated`). Created = 0: the diff adds no file (the Fite file is a rename of an existing person id, and the other two exist). Updated = 3: one rename with changed content (R095) and two modified files. No person is removed or merged: no file is deleted and no id changes.
If the weekly refresh already changed Arkansas data since 12-03, a different "updated" is data: report the lines.

## Stop rules
Stop and reply, no real run, if: processed is not 389, created is not 0, or updated is not 3; any "went missing" or "removed via merge" line; any `no such post`, error or traceback; any created jurisdiction or organization line; anything outside Arkansas; main moved and the diff is not the three files.

## Not authorized
Any other state; `all`; any scrape or probe; any bill re-import or load-only re-run (the four bills re-resolve at Arkansas's next import, a separate go); `people_refresh`; relink; recompute; archive; manifest rollout; ddp-sync restart; image; routing; LegBot; Voatz; switch-on; a restore; moving or pulling the live people checkout. The commit holds for a go note quoting Ramon's own words. Rollback: a database restore to the restore point (needs Ramon's own go); the loader has no undo.

## What I check afterwards
* Counts per run match the trial; the repeat `--safe` reads 0 / 0.
* Arkansas persons total unchanged (+0); Arkansas people with a membership unchanged (Fite already had memberships from her retired file).
* The three people each have a new role starting 2027-01-11 (Fite House 24; Shephard Senate 15; Wooldridge Senate 21); Shephard's House 79 and Wooldridge's House 1 roles end 2027-01-11.
* Current-role counts today unchanged: House 100 and Senate 35 (the new roles start in the future). With a lookahead date of 2027-01-12 the three seats show two holders each until the January catch-up, and House 1 and 79 show no holder until their successors are added.
* `quality_check.py --structural ar` after the load; unresolved sponsors on the four bills stay 4 of 49 until the next Arkansas import re-resolves them.
* No other state changed. Then post the numbers on OPEN-1022.

## Timing note (for the PM, not a request)
Sunday 2026-12-20 10:00 UTC the weekly people refresh loads every manifest state with `people_refresh: true`, which includes Arkansas, so this change would load by itself then (it would load the then-current people main, not this pinned commit). An explicit load matters only if it should not wait for Sunday.

## What re-imports the four bills (for the PM, not a request)
A people load does not re-resolve stored sponsors. The next Arkansas scrape and import does (core re-resolves every bill it receives). Two ways: (a) ddp-sync's Arkansas entry at origin/main, weekly Tuesday 12:00 UTC (SYNC-231; its comment still says HELD, so whether the host runs it is not verified), earliest 2026-12-22 after a load; (b) a manual run or load-only re-run, which needs its own separate go from Ramon.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
