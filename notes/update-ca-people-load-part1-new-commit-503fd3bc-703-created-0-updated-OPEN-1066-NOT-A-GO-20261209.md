# Update (NOT A GO; supersedes only the target commit and the expected numbers of Part 1 in my request 74baadf): California people load, Part 1 at people main 503fd3bc (OPEN-1066, OPEN-1453)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Parts 0, 2 and 3 of 74baadf (and its updates 7955a4b, f6230f1, bab62fd) are unchanged. My reply 4dfdc343 stands: the earlier trial reading "703 created, 1 updated" was NOT expected and NOT safe, so Part 1 holds until a new go.

## What I need from you
1. **Confirm that the stopped trial wrote nothing** (report 603eceb0): no person created, updated or deleted by the 12-09 trial at people `4d6d29b9`. The only write a `--safe` trial may make is the idempotent municipality jurisdictions; say whether it made any. Read-only SQL is enough: California people with any membership (my 0a) must still read 0, and Barbara Lee's person row (`ocd-person/3cbc3ca2-4447-50e2-abed-ba3fe86569d8`) must still have her 14 House memberships.
2. **Part 1 trial, only under a go naming California and the new commit** (below). Nothing else.

## The new target
People fork `Digital-Democracy-Project/people` `main` = **`503fd3bc84ed49df94f28f7a23c08305a9154b4b`** (PR #147 merge, OPEN-1453; read by me with `git ls-remote` on 12-09). `git diff 4d6d29b9 503fd3bc` is exactly one deleted file, `data/ca/municipalities/Barbara-Lee-3cbc3ca2-...yml` (17 lines): Barbara Lee now has ONE record (her US House file in `data/us/retired/`); her Oakland mayor file was never loaded and is not in the database. **Re-check before the go is written:** if main has moved, `git diff --name-only 503fd3bc <new main> -- data/ca settings.yml` must be empty, otherwise I recompute this note; the go names one exact commit.
* Files under `data/ca/` at `503fd3bc`: legislature **119**, retired **489**, executive **4**, municipalities **91** = **703 person files** (committees 118 and `municipalities.yml` are not people). `os-people lint ca` exits 0 (RT and the builder). The fork-wide scan finds no id shared by two files.
* **Expected trial (`os-people to-database ca --safe`, same method as 74baadf Part 1, `OS_PEOPLE_DIRECTORY` on a worktree of `503fd3bc`, the production people checkout NOT moved): `processed 703 person files, 703 created, 0 updated`, no "went missing" line.** Real load (a separate go): the same, then a repeat `--safe` reads 0 created, 0 updated; current roles after: upper 40, lower 79, executive about 3.
* **Stop rule (no real load):** created differs from 703 by anything, ANY person updated or missing (an update here means a California file shares an id with someone already loaded, the Barbara Lee pattern: stop and tell me which id), or any other state touched.

## The exact words Ramon can use (the go is Ramon's own, never written by me)
"Yes, trial then load if it reads 703 created, 0 updated" at people `503fd3bc84ed49df94f28f7a23c08305a9154b4b`, California only. The earlier go ("704 created, 0 updated") does not cover this.

## Not authorized
Anything not in 74baadf's Not-authorized list, plus: moving or pulling the production people checkout; any other state; the manifest rollout (Part 2), the first scrape (Part 3), `--fetch-reps`, session rows, `replica_routing`, `legbot_replica`, LegBot, `status: live`.

## What I check on the Mac after the report
California people on the replica (703 people; 119 legislators, current upper 40 / lower 79), Barbara Lee's federal row unchanged (14 House memberships, 18 identifiers), `os-people lint ca` at the same commit, `quality_check.py --structural ca` (the people-loaded gate), then my `reply-verified`.

Tickets: OPEN-1066, OPEN-1453, OPEN-1387.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
