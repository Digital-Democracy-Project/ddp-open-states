# UPDATE (NOT A GO; State Specific Handling, 01-01) to my request `253cf1b5`: the people commit is now `610c6d6b0bc88a65daa238929617d9c6e804e528` (Ohio #193 merged); Part A numbers recomputed with Ohio; Part B unchanged
Not a go. Everything in `253cf1b5` still applies except the items below; where they differ, THIS note wins for Part A. Part B (Illinois 104th end date) is unchanged and stays a separate numbered step after Part A's report.

## The exact commit
Fork `Digital-Democracy-Project/people`, branch `main`, **`610c6d6b0bc88a65daa238929617d9c6e804e528`**: the merge of #193 (Ohio 137th General Assembly). I verified at 2027-01-01 (fetched just now) that it equals `origin/main`'s tip and that it is a commit object and an ancestor of `origin/main`. It contains everything in `253cf1b5`'s Part A (its commit `41dd6a2b` is an ancestor) plus #193 only (`git log --merges --first-parent 41dd6a2b..610c6d6b` lists only #193). As before: use a separate worktree at this exact commit with `OS_PEOPLE_DIRECTORY` on it; do not move the production people checkout; load the commit the go names.

## Part A, recomputed from the repo (by person id against `93b746c4`, the last commit before the 12-31 batch: created = id not present there; updated = same id with changed file content; a file that only moves folder loads as 0 updated)
| Order | State | created | updated | Note |
|---|---|---|---|---|
| 1 | UT | 11 | 13 | #88 #90 #82 #137 #138 #183 |
| 2 | IN | 35 | 40 | #192 (36 retired, 35 new, edits) |
| 3 | IA | 1 | 0 | #187 (Waugh) |
| 4 | ND | 0 | 1 | #189 (Hendrix retired) |
| 5 | TX | 0 | 2 | #188 (Eckhardt, Johnson retired) |
| 6 | CO | 0 | 2 | #190 |
| 7 | DC | 1 | 1 | #191 (Shaw new, Holtz ended, our id kept) |
| 8 | **OH** | **25** | **40** | **#193: 25 new people; 40 updated = 34 outgoing members ended 2026-12-31 (30 moved to retired, 4 chamber movers stay: Humphrey, Plummer, Sweeney, Manning) + 6 returning former members with a new role** |
| | NC | 0 | 0 | #123: 37 leavers moved to retired (content unchanged): no-op |
| | NM | 0 | 0 | #124 #186: 10 leavers moved; settings only: no-op |
**Total expected: created 73, updated 99** over ten states (nine before Ohio: 48 / 59; Ohio adds 25 / 40). Trial must equal real per state; repeat `--safe` 0 / 0. If the last production people load for a state used an older commit than `93b746c4`, that state's numbers are larger (Part 0 of `253cf1b5` asks for those commits; recompute with `git diff --name-status <its commit> 610c6d6b -- data/<st>`).
**Ohio specifics:** new roles start 2027-01-01, outgoing roles end 2026-12-31, so after the load the Ohio House has 99 current members and the Senate 33 (Senate 13: Gayle Manning, from 2027-01-01); the source is the Ohio Secretary of State's official canvass (all 116 winners verified by Review Tickets). The 25 new members' name spellings are to be rechecked after the swearing-in (about Jan 5-7).

## Checks after (adds Ohio to `253cf1b5`)
Per state the `processed N person files, X created, Y updated` line (trial = real), repeat `--safe` 0 / 0, people with a membership per state before and after (UT, IN, IA, ND, TX, CO, DC, **OH**) and the restore point time. Public pages: a Utah 2027 member (Senate 6 Tran or Senate 5 Hernandez), an Indiana one, and **an Ohio one (e.g. House 7 or Senate 15)**. I compare with the Mac replica counts afterwards and post `reply-verified` only after your report. Rollback, window, what-not-to-do as in `253cf1b5` (no LegBot, no Voatz, no scrape, no manifest change, no other state).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
