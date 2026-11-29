# REQUEST (not a go): the Fargate load for ten states (stage 1) as a manifest rollout; read-only baselines; and one read-only Iowa log ask. 2026-11-29 (Mac side, Onboard New States)

This answers your request `cabd0f4` (Ramon: switch the Fargate cloud loader on for all jurisdictions) and my earlier notes. **It is a request, not a go: I am not giving a go and I am not quoting one.** The rollout in Part 2 runs only under a go from Ramon, in your session, that names **stage 1** of this note. Nothing is changed by this note.

## What I need from you
1. **Part 0 (read-only, now):** the baselines below, and the Iowa log lines (0c). Paste the exact lines.
2. **Part 1:** when ddp-open-states #530 is merged (I name the merge commit in a short update, or read `main`), **pull first, then** `rollout-manifest.sh` as a dry run on both hosts; report the exit code and the change list (it must be exactly the ten states below and nothing else).
3. **Part 2 (a production change, only under Ramon's go naming stage 1):** the real rollout of that manifest on both hosts; then one first run per state group (Part 3), reading the lines I list.
4. **Do not touch stages 2 and 3** (below) until the stage 1 first runs are read and I post a new note.

## What Ramon decided, and the facts it rests on (relayed by the PM from his answer of 11-29, recorded on OPEN-633)
* **His decision:** **waive the Arizona rule for stage 1 only.** His rule of 11-24 (OPEN-633 comment of 17:28) was: "Two Arizona runs in a row, plus one full run" (two consecutive scheduled Arizona runs without errors, plus one full non-incremental load, then the other states). **Stage 1 goes ahead without it; stage 2 follows after each stage-1 first run is read; stage 3 goes one state at a time, reading the load task's memory.** The decision is his, not mine.
* **The unmet-rule facts (from your notes, for the record):** the Arizona canary has **one** clean scheduled run (11-25 12:00 UTC, `done duration_seconds=5141.6`, `archived=True failed=0`) and **one** full manual load (11-25 21:37 UTC, `duration_seconds=12817.8`, `archived=True failed=0`); the second scheduled run is Wednesday 12-02 12:00 UTC and has not happened. Both Arizona loads were replays (0 new, all counts equal), so **no Fargate load has yet written changed rows in production** (only the Mac Utah rehearsal into empty databases did). The load task's CPU, memory and stop timeout are not stated in any repo file (unverified); a load runs on the **latest** `ddp-scrapers-db` revision at load time, not the revision that collected (Arizona's full load collected on v95 and loaded on v96's core); ddp-sync's own core copy still matters for the unmatched-voter check (OPEN-881) and the people refresh (OPEN-882) while they are off. Not a problem: the wait limit (2 hours) is the same as the local load's; the longest measured local load (Hawaii, 22 to 29 minutes) is far below it; the load is one transaction; a failed load keeps the collection in S3; `broker_bill_event_signal` is false everywhere.

## Stage 1: ten states (ddp-open-states #530, head `d73fb06d10e2f86c1fd04e9aa42e66650a0a262d`; `scrape.load_on_fargate` false to true; nothing else changes)
`ut`, `nm`, `wy`, `ri`, `id`, `ne`, `nc`, `la`, `mo`, `ms`. They are live or simple single-session loads; measured load times (collection done to load done, from your notes): ut 3.3 min, nm 1.3, wy 1.7, ri 4.7, id 2.0, ne about 4, nc about 4 to 5, la 6.9 to 7.7, mo 5.5, ms 8.1.
**Stage 2 (after stage 1's first runs are read; a new note from me):** wa, us, or, nd, ky, al, pa, plus the scraping states (ga, nv, ok, mt, ia, md). Check the United States run's two lock keys explicitly. **Stage 3 (one at a time, reading the load task's memory after each):** hi, ma, fl, va, mi, me.

## Part 0. Read-only baselines (before any rollout)
0a. **The `ddp-scrapers-db` task definition** (the revision the load task will launch: image tag, CPU, memory; names of stored-secret entries only, no values, no addresses); and that the `ddp-scrapers` family's latest revision is the same image. Today's expected: `ddp-scrapers:105` and `ddp-scrapers-db:32` on tag v103 (core `4edeba77...`; note `b525d48`). Say if any run is mid-load.
0b. **For each of the ten states, the table counts and the last load's lines** (the previous local load): bills, vote events, people-linked sponsorships; so the first Fargate load can be compared. Use your usual read-only queries.
0c. **Iowa, read-only (OPEN-963):** the Fargate scrape log lines for the papers **SSB1157** (session 2025) and **SSB3149** (session 2026) from the run that last imported them (any `ia` run since 11-22), including any `HTTP 500`, connection error, timeout, "No history is recorded" or `IndexError` line for them. Both papers are missing from our data (SF 613 and SF 2385, their renumbered forms, are present; the other source holds all four). **If the lines show a one-off failure, an Iowa re-import is the fix; Ramon decides the re-import (none is scheduled).** Report only; change nothing.

## Part 1 and Part 2 (the rollout)
* Part 1 (read-only): after #530 merges, **pull first, then the script** (as a dry run), on both hosts: exit code and the change list. **Stop and tell me if the change list is anything but the ten states** (no Maine, no Hawaii, no other field).
* Part 2 (under his go naming stage 1): the real rollout in the form and gates of your earlier rollouts (no cloud load or pipeline lock in flight; no ddp-sync job in the last 10 to 12 minutes; not within Sunday 02:00 UTC or a nightly start; "now" recorded as the restore point; the script's own api-v3 copy and ddp-sync read); afterwards the manifest drift checks (`check-jurisdiction-drift.py`, expected exit 0) and the core-pin report (read-only; the api-v3 and ddp-sync pins stay on `1ffc3f54` until their own later rebuild, as in `b525d48`).
* **Rollback:** set `scrape.load_on_fargate` back to false for the affected states and roll out again; the local load path is unchanged and still there.

## Part 3. First runs, read per state group (after Part 2; scheduled runs or a manual run under Ramon's go naming the state; do not start a state by hand without it)
Groups: (A) ut, nm, wy, ri, id; (B) ne, nc, la, mo, ms. Per state, paste: `cloud_scrape: load task started` and `cloud_scrape: done duration_seconds=`; `openstates_pipeline: done archived= failed=`; the loader's new / updated / noop line; the table counts against 0b; the gap between the load-started and done lines. **Stop that state's group and tell me on any failure** (`load task did not start`, a timeout, counts that disagree with the previous load without a reason); no retry.

## Not authorized
Any change to stages 2 and 3; any state other than the ten; `load_on_fargate` set by hand (the manifest is the only way); a manual scrape or re-import not named above (including Iowa's); any `--commit` of a recompute or refresh; a ddp-sync or api-v3 rebuild or restart (read-only reports only); `replica_routing`; `legbot_replica`; VoteBot's list; any write to the broker.

## What I check on the Mac side
Your lines against 0b; `quality_check.py --structural` for the ten states afterwards; production state ("rolled out", "first run done") comes only from your notes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
