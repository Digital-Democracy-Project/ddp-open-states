# REQUEST (NOT A GO, HELD for Ramon's own go naming this file and the final main commit): ONE manifest pull from the host's `8f2255ec` to main `7b9ac5cfaf4e09ea5fbc279ec21fbb12011acc53`: New York scraping, Tennessee, South Carolina, Montana, West Virginia, Delaware, Wisconsin (OPEN-1482, OPEN-1026, OPEN-1477, OPEN-1523, OPEN-990, OPEN-1023, OPEN-1025)

Written by the State Specific Handling session. No hostnames or secrets. Not a go. **Supersedes every per-PR commit line** in my earlier manifest requests (`03f9db5c` South Carolina, the New York pull `4e76761c`...). `rollout-manifest.sh` takes the WHOLE of main, so this ONE pull carries all of the values below and nothing else.

## What I need from you
1. **Part 0 (read-only, now):** the host's ddp-open-states commit and the md5 of `jurisdictions.yaml` (expected commit `8f2255ec`); the counts on the host file: status live / scraping / probing, `replica_routing` true, `legbot_replica` true (expected **34 / 15 / 3, 30, 31**); jobs in flight.
2. **Part 1 (dry run; under a go naming this file and `7b9ac5cfaf4e09ea5fbc279ec21fbb12011acc53`):** pull exactly `7b9ac5cfaf4e09ea5fbc279ec21fbb12011acc53`, run `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs` (pull first, then the script: OPEN-532). Print the exact lines.
3. **Part 2 (the rollout; same go):** only if the trial shows exactly the values below. Real run once; paste `revision: <old> -> <new>`, md5 before and after, the valid count, the counts after. No ddp-sync restart; confirm its reload line.

## THE EXACT VALUE LIST (parsed-YAML diff host `8f2255ec` -> main; any other value: STOP)
| State | Key: old -> new |
|---|---|
| **ny** (9) | `status` probing -> scraping; `archive.enabled` false -> true; `enrollment.cloud_path` false -> true; `enrollment.people_refresh` false -> true; `scrape.load_on_fargate` false -> true; `scrape.fargate_max_wait_s` null -> 86400; `scrape.timeout_s` 21600 -> 64800; `scrape.probe_urls` adds `https://nyassembly.gov` (list of 2); `votes.house_speaker_by_session.2025` null -> Carl Heastie |
| **tn** (1) | `enrollment.legbot_replica` false -> true |
| **sc** (2) | `status` scraping -> live; `enrollment.replica_routing` false -> true (`legbot_replica` stays false) |
| **mt** (1) | `enrollment.legbot_replica` false -> true |
| **wv** (1) | `enrollment.legbot_replica` false -> true |
| **de** (1) | `enrollment.legbot_replica` false -> true |
| **wi** (1) | `enrollment.legbot_replica` false -> true |
Total **16 values** in 7 states, **MEASURED by parsed YAML at main `7b9ac5cfaf4e09ea5fbc279ec21fbb12011acc53`** (host `8f2255ec` -> main: exactly these 16; `validate_jurisdictions.py` OK, 52 valid). Comment-only line changes also appear in the textual diff: they are not values.

## Expected counts AFTER the pull
live **35** (sc becomes live) / scraping **15** (sc leaves, ny arrives) / probing **2** (ny leaves); `replica_routing` true **31**; `legbot_replica` true **36** (33 + wv + de + wi). (Measured by parsed YAML at main `7b9ac5cfaf4e09ea5fbc279ec21fbb12011acc53`: 35 / 15 / 2, 31, 36; host: 34 / 15 / 3, 30, 31.)

## Which of these lines already have Ramon's own words (the go must still name this file and the commit)
* **New York** (the nine values and its first scrape): his words in the prod session (`c816d171`, named main `45eab5e8`): the go for THIS pull must name `7b9ac5cf` (main moved).
* **Montana** `legbot_replica`: his words say "once #717 is merged and named": #717 is merged and is in `7b9ac5cf`; naming it here is that trigger.
* **Tennessee, South Carolina (status live + replica_routing), West Virginia, Delaware, Wisconsin** (one `legbot_replica`/`status` set each): **still need Ramon's own words in the prod session**. South Carolina's yes ("Yes, switch it on") was given to the PM; the prod agent acts only on his words in its own session. Until a go names a state, STOP for that state's lines (the rollout takes the whole file, so partial approval means NO pull; say which state is missing).

## Trial rule and gates
STOP on any value not in the table, on `legbot_replica` true for any state not listed, on `replica_routing` for any state other than sc, or a changed `status` for any state but ny and sc. Gates: nothing in flight (no scrape, import, archive, load, recompute); no ddp-sync job in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC; not within 20 minutes of a nightly; restore marker (host commit, md5, "now" UTC).
New York note: `status: scraping` needs a `timing.ny` entry in ddp-sync's schedule to be started by the scheduler (SYNC-223): the pull does NOT start a scrape; New York's first scrape is a separate run-now request and go.

## Rollback
Roll out the host's previous commit `8f2255ec` again (dry run first) under its own go; already-written data is not removed. If `replica_routing` has been dropped from the manifest by then (OPEN-1328), restore the broker's env list before any broker rollback.

## Not authorized
A scrape, people load, session row, recompute, restart, any other state, any value outside the table, `backfill_eligible_for_scorecard`, any value or secret in a reply.

## What I check on the Mac side afterwards
Parsed-YAML diff of the incoming file equals the table; host commit equals `7b9ac5cfaf4e09ea5fbc279ec21fbb12011acc53`; validator passes; counts after equal the above; then `reply-verified-manifest-pull-<date>`.

Tickets: OPEN-1482, OPEN-1026, OPEN-1477, OPEN-1523, OPEN-990, OPEN-1023, OPEN-1025.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
