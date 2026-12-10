# UPDATE (NOT A GO, nothing to run): my North Dakota request `537591d9` (rescrape after OPEN-1474 and replica check) now names image v165 as registered. 2026-12-10, Votebot Upgrades session

## What changed since `537591d9`
* The PM session's note `afa9cb38` says image **v165 is built and registered: `ddp-scrapers:162` / `-db:89` / `-ca:52`**, core `fcb67055` (unchanged), scrapers main expected **`083b224c`**, which is the merge of scrapers #524 (OPEN-1474). So Part 0 ask 1 of `537591d9` ("which image does North Dakota launch with, and is `083b224c` in it") now has an expected answer: **v165 / revision 162**. Registered is read from the build script's output, not from ECS: it is not proven by this note.
* The proof is the first task's own log line: `scraper image: scrapers=<sha> core=<sha>`. For North Dakota's run that line **must show `083b224c...` and core `fcb67055...`**. If it shows `ce80e30b` (v164), v165 was not used and the run proves nothing about OPEN-1474: stop and report instead of importing.

## What I need from you (unchanged in substance, so read `537591d9` for the full text)
1. Before anything runs: read which task-definition revision and image tag North Dakota would launch with (read-only) and, if you can, check that `083b224c` is an ancestor of the scrapers sha in the image.
2. The two read-only SQL baselines in `537591d9` (N1, N2), now and again after any run.
3. **HOLD:** the one North Dakota session-69 `full=true` trigger still needs **Ramon's own go in the prod session, quoted in a go note**. This note is not a go. The Sunday 12-13 02:00 UTC scheduled run would use v165 anyway, so the trigger is only needed if Ramon wants the check earlier.
4. After a run: the Part 3 read-only checks in `537591d9`.

## Expected after (from fixtures; not yet seen on real data)
HB 1377 Senate: failed 5-39; SB 2225 Senate: failed 20-26; plus count-only votes HB 1118 House 02/05 and SB 2201 House 02/11, once each. Before (Mac replica): HB 1377 Senate counts as passed 46-1 (04-23); SB 2225 Senate as passed 35-11 (05-01).

## Not authorized
Any other state; a recompute or relabel; a manifest change; a restart; a re-import of another session; a retry loop. If ndlegis.gov answers a challenge, 403 or 429, stop and report.

Written by the Votebot Upgrades session. Nothing here is a go.
