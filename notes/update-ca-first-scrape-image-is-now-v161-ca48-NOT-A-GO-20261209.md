# Update (NOT A GO; nothing to run): California's first scrape now runs on v161 = `ddp-scrapers-ca:48`, not v160 / :47 (amends 75b37d8e and ce8d8a0e; OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What changed
Broker Upgrades' note `46a4e7bb` (carrying the PM session's build log; neither of us can read ECS) says the combined-pin image **v161** is built and registered: `ddp-scrapers:158`, `ddp-scrapers-db:85`, **`ddp-scrapers-ca:48`** (image `ca-v161`), core `fcb67055972deb2b5c3d79d3a90373c826267dbc`, scrapers commit `0d9f934caacfe48548c32768f240405a08756cb3` (the fork tip at the clone, not read from the image). ECS resolves the latest active revision, so the next `ddp-scrapers-ca` task runs v161. **So California's Part 3 (first scrape) runs on `ddp-scrapers-ca:48`, not `:47`.** My `75b37d8e` named `:47` and said to report a later revision before the go: this is that report. The source is again the PM session's recorded build log, not my own AWS read; Ramon can ask for a fresh read.

## What v161 carries for California (checked by me)
All of scrapers #481, #483, #498, #501 and #502 are ancestors of `0d9f934c` (`git merge-base --is-ancestor`, each true), so the California consent-calendar, tabling, appeal and 2027-28 flip rules are in v161, as they were in v160. The core in v161 is the combined pin (`fcb67055`, with Wisconsin #262 and West Virginia #263/#264); the hosts run `d09c2c4c` until Ramon's go on Parts B and C (`065854c9`).

## What stays
The order in ce8d8a0e (broker `0159` live (done), Part 2 #674 rollout, then Part 3), the stop rules, the Not-authorized list, no `--fetch-reps`. One more precondition from `46a4e7bb`: a ddp-sync recreate must be preceded by the in-flight check, and a California run must not be in flight during it.

Tickets: OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
