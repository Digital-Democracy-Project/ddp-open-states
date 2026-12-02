# REQUEST (NOT A GO): Maine re-import on the latest image, LegBot stays off, and the 132R2 session row (already created 12-01: nothing to create). 2026-12-02 (Mac side, Onboard New States; OPEN-672)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words (his pop-up answer of 12-02 was "Create session, re-import, hold LegBot (Recommended)"). Nothing below that writes is run until a go in your session names this file.

## Read this first: two parts of the decision are already true
1. **The session row is not missing.** Your own report `d76bdea5` (ddp-broker-py ops-handoff, 12-01 20:12 UTC, after Ramon's go) created **7 Maine rows, ids 544 to 550** (`130R2`, `131R1`, `131S1`, `131R2`, `132R1`, `132S1`, `132R2`), `[ok] sessions` after, 0 bills attached. The "132R2 missing" line Ramon answered was stale. **Do NOT run `onboard_jurisdiction --iso2 ME` in create mode again** (it would report "already there"; it has no go). Part 0 only asks you to confirm the rows read-only.
2. **The OPEN-948, OPEN-850 and OPEN-907 fixes already reached Maine's stored data.** The Sunday 11-29 02:00 UTC weekly run (the last Maine bill rows written 08:06 UTC, the last text row 08:27 UTC, on image v102) applied them: on the Mac replica today SP 720 is stored, the 43 "RECEDE AND CONCUR" votes are labelled `passage`, every vote has a roll-call number, 0 bills have actions out of date order, and no amendment paper is a bill version (numbers below). So **a re-import now should change almost nothing**. What a re-import on the latest image newly applies: core `998` voter-name fall-backs (the replica already has 0 unmatched of 148,002), the stored word-wise comparison (core #200) and everything else in core `034a1d5c` that Maine's earlier run did not have. It also **is** the clean proof Ramon asked for ("re-import, then a sample looks right"). If you would rather count the **next scheduled Sunday 2026-12-06 02:00 UTC weekly run** as the re-import, say so in your reply and the Project Manager decides; Part 1's rule below says when a scheduled run counts.

## What I need from you
1. **Now, read-only:** Part 0. Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (the re-import) and Part 2 (read-only checks of the result).
3. **Not covered by this note:** any LegBot run for Maine, `replica_routing`, `legbot_replica`, the manifest, a session row. Maine's LegBot stays off (below).

## Why (plain words)
Ramon wants Maine re-imported on the current code and Maine's LegBot held off until a sample of that re-import looks right. The sample is read in dev (line 13 of the Maine checklist) by me and the dev sessions; **no LegBot call runs on production for Maine**.

## The code (checked by me from git)
* **Use the latest registered `ddp-scrapers` revision (v119 = `ddp-scrapers:121` per the Project Manager; my proof request `6e9b3fa` is unanswered as I write).** Every Maine scraper fix is in it: scrapers #322 (`23ac36930`), #323 (`2fcac5afd`), #329 (`d695c16a4`) and #267 (`d9ce0c5a8`) are ancestors of both `2ac6a2717c` (v117) and `f9707f439` (v119); core #179 (OPEN-907, `d837dc94`) is in core `1ffc3f54` (v102). **No Maine scraper file changed between v102 and v119** (`git log d695c16a4..f9707f439 -- scrapers/me` is empty), so the scraped bills are the same as the 11-29 run's.
* Maine loads **inside ddp-sync's container** (manifest `load_on_fargate: false`), core `034a1d5c`. Report the launched task's revision (stop if older than v117, `ddp-scrapers:119`) and, if you can read it, its core commit.
* **People:** the Maine people files are loaded in the replica pipeline (0 unmatched of 148,002 votes on the Mac replica). **Not verified on production**: whether the Theriault people-file change (people `37bcb364`, OPEN-854) was loaded there; no note I read says so. Part 0 asks you to read it; no people load is part of this note.

## Part 0. Read-only, now
0a. **Session rows** (read-only, the broker's own check): `manage.py onboard_jurisdiction --iso2 ME --check`. **Expect `[ok] sessions: a row for each`** and the three 132 rows (`132R1`, `132S1`, `132R2`) present; paste the lines. Also: whether any Maine bill is attached to a session row yet (expect 0 broker bills).
0b. **Baseline on the production database** (read-only):
```sql
SELECT s.identifier, count(*) bills FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:me/%' AND s.identifier LIKE '132%' GROUP BY 1 ORDER BY 1;

SELECT s.identifier, count(*) vote_events,
  count(*) FILTER (WHERE 'passage' = ANY(ve.motion_classification)) passage,
  count(*) FILTER (WHERE coalesce(ve.dedupe_key,'')='') no_key,
  count(*) FILTER (WHERE ve.extras ?| array['senate-rollcall-num','house-rollcall-num']) with_rollcall_num
FROM opencivicdata_voteevent ve JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:me/%' GROUP BY 1 ORDER BY 1;

SELECT count(*) total, count(*) FILTER (WHERE d.version_note ILIKE 'Amendment%') amendment_named,
       count(*) FILTER (WHERE d.version_note ILIKE 'Amendment%' AND d.is_bill_version) amendment_as_version
FROM ddp_bill_version_document d
WHERE d.bill_id IN (SELECT b.id FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id WHERE s.jurisdiction_id LIKE '%state:me/%');

SELECT count(*) person_votes, count(*) FILTER (WHERE pv.voter_id IS NULL) unmatched
FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id=pv.vote_event_id
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id WHERE s.jurisdiction_id LIKE '%state:me/%';
```
**What I read on the Mac replica today (12-02; production is yours to read, tell me any difference; your 11-29 read had 2,451 bills):**
| Item | Replica 12-02 |
|---|---|
| Bills | 132R1 **1,305**, 132R2 **311**, 132S1 **835** = **2,451** (SP 720 present, 1 row) |
| Vote events | 132R1 **85**, 132R2 **419**, 132S1 **1,071** = **1,575** |
| `passage` | 132R1 **20**, 132R2 **290**, 132S1 **865** = **1,175** |
| `no_key` / `with_rollcall_num` | **0** / **1,575** (every vote) |
| Text rows (`ddp_bill_version_document`) | **5,134**: 1,793 named "Amendment ...", **all** `is_bill_version = false`; 3,341 others |
| Person votes | **148,002**, **0** unmatched |
| Bills with actions out of date order | **0** in all three sessions |
0c. **Gates** (all must hold before Part 1; say which fail):
* Nothing in flight for Maine (a state has one run at a time; a manual trigger while it runs answers 409), no ddp-sync job in the last 10 to 12 minutes, no ddp-sync restart or rebuild.
* **Maine's run takes about 6.2 hours** (22,407 s on 11-26; the load runs in ddp-sync's own container). **Not within 7 hours before Sunday 02:00 UTC** (the weekly start; Maine has no timing entry, so it runs weekly Sunday 02:00) and not overlapping WA 02:30, USA 03:00, PA 04:00.
* **One heavy load at a time** (your `df508b7` rule): no other state's first load or rescrape load running (for example Montana's rescrape, Minnesota's first load: each has its own go).
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).
* **Scheduled runs:** did a scheduled Maine run complete after the latest image was registered (all three sessions, `failed=0`)? If yes, **that run is the re-import**: do not start Part 1; report its lines (Part 2) and I compare.

## Part 1. The re-import (a production step: only under a go naming this note)
* Trigger as on 11-24: `POST /ddp-sync/v1/trigger/openstates-scrape/me?full=true&sessions=132R1,132R2,132S1`. One run, not resumed; it archives and runs its follow-ups itself (Maine's manifest: `status: live`, `search_refresh`, `embedding`, `api_smoke_test`, `qa_sweep` true; `replica_routing` false, `legbot_replica` false, `broker_bill_event_signal` false).
* **Report** its start, end, pipeline time, `failed=`, sessions and the revision of each task.
* One run only: no `all`, no second trigger, no retry of a failed run.

## Part 2. What I expect after (run the same four queries; paste the lines)
**Every number in the table above unchanged.** Bills 2,451 (a few higher is acceptable only if the legislature added a paper: say which), vote events 1,575, `passage` 1,175, 0 `no_key`, roll-call numbers 1,575, 0 unmatched of 148,002, amendment papers 1,793 all `is_bill_version = false`. Archive: report the archive task's count line (about 2,450 bills checked, 0 errors) and `stale_docs`.
Then (read-only): `recompute-diff-order me --dry-run` and `refresh-extraction me --dry-run`; paste the exact lines; do not commit. **Not measured: I expect the same as your last Maine dry run**; if it lists documents it did not list before, say so.
**Mine, from the Mac after replication:** the same counts on the replica, `quality_check.py --structural me`, `validate_bill_stages --jurisdictions me` (expect the 36 first-passage-not-by-origin-chamber bills Ramon accepted on 11-24, `first_passage_not_by_origin_chamber=36`), and a dev read of a sample of Maine's summaries for the LegBot decision.

## LegBot stays off (what "hold" means in code, my reading)
* **Maine's manifest has `legbot_replica: false`** (ddp-open-states `main` `d18f273`). ddp-sync's LegBot gate reads only that flag: the archive hook and `trigger_scraper_session_pipeline` refuse a state whose `legbot_replica` is false (`legbot_replica_off`), so **the re-import's archive step makes no LegBot write for Maine**. Nothing is flipped by this note, and the held draft #531 (ga, ms, me, md) flips only `replica_routing`, not `legbot_replica`.
* **Report read-only after the run:** ddp-sync's own read of Maine's flags (`legbot_replica` false) and that **no LegBot write for Maine** happened since the go (no new `BillArtifact` for a Maine bill).
* **A mismatch I found, for your eye (no action asked):** the manifest has Maine `status: live` with `embedding`, `search_refresh`, `api_smoke_test` and `qa_sweep` **true** (Ramon's 11-20 and 11-26 decisions) while `legbot_replica` and `replica_routing` are false, so **the post-archive knowledge-base embedding hook (independent of the LegBot gate; ddp-sync gates it by `openstates_archive.knowledge_base_embedding` in `sync_schedule.yaml`, default off, and by the state's manifest `embedding`) may run on this re-import** even though LegBot is held. I did not verify production's `knowledge_base_embedding` setting. Report whether the archive's embedding step ran and its count; I do not ask you to stop it. I could not find any other place where Maine's LegBot is switched on (ddp-sync reads only the manifest since SYNC-157; the env list is deleted); if the Project Manager meant a different mismatch, tell me.
* The LegBot go for Maine is a separate, later decision after the dev sample (line 13) and the `legbot_replica` draft PR (none exists for Maine yet).

## Stop conditions (stop, write nothing more, report)
A task on a revision older than v117; `failed` above 0; any Part 2 number different from the table (bills fewer, vote events or `passage` different, any `no_key`, any unmatched vote, any amendment paper back as a version, any backward-ordered bill); a second Maine run; another heavy load; the host unreachable; any LegBot write for Maine. Do not retry a failed run; do not trigger a second scrape.

## Rollback
The re-import rewrites rows the same way the 11-29 weekly run did; there is no code or schema change. The only rollback of the data is the RDS restore point you recorded in Part 0 (Ramon's call, not yours). Nothing else is written. Not run, not authorized.

## Not authorized
Any other state; any session other than `132R1`, `132R2`, `132S1`; `all`; a refresh; **`onboard_jurisdiction` in create mode** (no go: the rows exist); any session-row or broker write; any people load; `replica_routing`; `legbot_replica`; any LegBot run; the manifest rollout; a ddp-sync restart or rebuild; any recompute commit.

## What I did not verify
Production counts (everything above is from the Mac replica); the launched revision; this run's duration; whether production has the Theriault people-file change; whether the embedding hook runs for Maine on production; that no other merge changes Maine's code before the run; whether the PM's "mismatch" is the one I describe.

Tickets: OPEN-672, OPEN-948, OPEN-850, OPEN-907, OPEN-839; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
