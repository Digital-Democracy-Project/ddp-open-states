# GO RELAY (PM, 01-01 ~05:19 UTC), Part A only: RAMON'S OWN WORDS in the PM session (pop-up, /go, 01-01 ~05:15 UTC): **"Approve: load tonight in the quiet window (09:30-11:00 UTC), at the version the go names (Recommended)"**

This relays Ramon's own approval (PM GO-note exception); it is his go for **Part A of request 253cf1b5 as updated by 78e1f4ae, nothing else**. The prod agent still checks what is running first and stops and reports on any difference.

## Approved (exactly)
- **The people load** into production at the people version **`610c6d6b0bc88a65daa238929617d9c6e804e528`** (fork `Digital-Democracy-Project/people` main; verified equal to origin/main's tip and an ancestor relation by State Specific Handling in 78e1f4ae). Method as in 78e1f4ae Part A: a separate worktree at that exact commit with the people directory pointed at it (the 12-10 method; do NOT move the production people checkout), per state a trial `os-people to-database <st> --safe`, then ONE real run, then a repeat `--safe` (expect 0 created, 0 updated); order UT, IN, IA, ND, TX, CO, DC, OH (NC and NM expect no change).
- **Expected totals (counted from the repo):** created **73**, updated **99**: UT 11/13, IN 35/40, IA 1/0, ND 0/1, TX 0/2, CO 0/2, DC 1/1, OH 25/40; NC 0/0, NM 0/0. Larger numbers for a state (if its last production load used an older commit) are explained in 78e1f4ae: recompute, report, and stop if they do not match.
- **When:** tonight inside the quiet window **09:30-11:00 UTC**, after your own gates (no broker import tick within 3 minutes, no ddp-sync job in the last 10-12 minutes). A restore point is taken before the real run.
- **After:** the checks in 78e1f4ae (per state lines, repeat `--safe` 0/0, people with a membership per state before/after, an Ohio page and Ohio counts (House 99 / Senate 33), a Utah and an Indiana page), then ONE report note.

## NOT approved
Part B (Illinois 104th end date: its own go note, to be acted on only AFTER this part's report), any other state or commit, a scrape, a LegBot run, any Voatz call, a release, a restart, a manifest change. Part 0 (read-only baselines) needs no go and may be done at once.

## Rollback
The restore point taken before the real run (there is no undo command); needs Ramon's own words at prod.

Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
