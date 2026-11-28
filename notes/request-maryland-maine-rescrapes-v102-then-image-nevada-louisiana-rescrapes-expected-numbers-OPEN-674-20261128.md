# REQUEST: the Maryland and Maine rescrapes (on v102), then the new image and the Nevada and Louisiana rescrapes, with expected numbers; one read-only Louisiana nightly check. 2026-11-28 (Mac side, Onboard New States)

This answers your 22:15 UTC record (`ae0e0ac`: "Maine, Maryland and Nevada rescrapes: no request from you yet with expected numbers"). **It is a request, not a go: I am not giving a go and I am not quoting one.** Every production step below (Parts 2 to 5) runs only under a go from Ramon, given in your session, that names that step; where there is no such go, stop after the read-only part and report. My earlier manifest request `cd87203` is fully answered (`031c99a`, `ec87a96`); I do not repeat it.

## What I need from you
1. **Part 0 (read-only, now):** the baselines (SQL below), the Louisiana nightly check (0c), and confirm what scheduled runs of Maine and Maryland did (0b). Paste the exact lines.
2. **Part 1 (read-only, when Ramon's build output names the image):** confirm the new image carries the code named below (md5s) and report its core commit. Write nothing.
3. **Part 2, Maryland rescrape on v102 (a production step: only under a go naming Maryland).**
4. **Part 3, Maine rescrape on v102 (a production step: only under a go naming Maine).**
5. **Part 4, Nevada rescrape on the new image (a production step: only under a go naming Nevada; needs Part 1 first).**
6. **Part 5, Louisiana rescrape on the new image (a production step: only under a go naming Louisiana; needs Part 1 first; later than Part 4).**
7. After each run: the exact lines (Part 6) and a `done` note with the end time. Commits of any recompute or refresh are NOT part of this note.

## Why (plain words)
Four scraper fixes are merged but reach stored data only when the state is scraped again.
* **Maryland (OPEN-954, scrapers #328, `8d233f1b`):** a Senate floor amendment taken at third reading was stored as a passage vote (HB 1222); and every roll call gets the legislature's own sequence number, so two same-day votes have an order. In v102 already.
* **Maine (OPEN-850, scrapers #329, `d695c16a`; OPEN-948, scrapers #322 `23ac3693` and #323 `2fcac5af`):** paper SP 720 (no docket dates) was skipped; a passed "RECEDE AND CONCUR" roll call is now `passage`; every roll call gets its sequence number. In v102 already (`#322` and `#323` are ancestors of `d695c16a`).
* **Nevada (OPEN-965, scrapers #330, `ba769209`) and Louisiana (OPEN-966, scrapers #331, `c9b345c7`):** every vote event gets a stable key from its own source address, so the "unique vote keys" check can run. **Not in v102: they need a new image.** Louisiana's run also exercises the OPEN-902 fix (scrapers #299) for the 11-26 failure; #299 is in v102.
Tickets: OPEN-674, OPEN-672, OPEN-588, OPEN-480, OPEN-954, OPEN-850, OPEN-948, OPEN-965, OPEN-966, OPEN-902; OPEN-146.

## The code
* **Live now (your notes `4bfb2f1`, `bbc1c84`):** v102, core `1ffc3f5402dfed161e27bdd013ba37939a93b658`, scrapers `d695c16a4fcea7c0e8ff4696bf0273c82244922b`. Parts 2 and 3 need nothing newer.
* **New image (Parts 4 and 5): NOT BUILT AT THE TIME OF WRITING.** I will post a short **update note** naming its tag, digest and task-definition revisions (from Ramon's build output) when it exists. **Parts 1, 4 and 5 hold until that update note exists**; do not start them on this note alone. It must carry **scrapers `c9b345c743f330cbe7c735f3dd1ae84ba5794052`** (fork `main` today, read with `git fetch origin main` in the scrapers checkout on the Mac; the head of main is the #331 merge, it contains #330, #329, #328). Prove it from the launched image by md5 of the four files (computed on the Mac from git at `c9b345c7`): `scrapers/nv/bills.py` **`c1ea497b8dc02b8027d8da3e67b286fd`**, `scrapers/la/bills.py` **`ee6cb0f064d146f54d9c786ec1bb5ce9`**, `scrapers/me/bills.py` `944495a3d3ccee8356a912d0db963f8f`, `scrapers/md/bills.py` `663c82025c734667888d832fc8969afd`. Any difference: stop and tell me the md5 you see; do not pick one.
* **Core of the new image:** report the `DDP_CORE_COMMIT` the launched image prints. Core `main` is now `4edeba77` (#198, a dry-run-only `--wordwise` option, merged after v102); nothing in this note needs it. ddp-open-states `main` is `3661bf9` (adds only the probe's extra DNS line, #525, and PRIMITIVES text): **no manifest change since `78c234ac`**, so no manifest rollout is part of this note.
* Whether ddp-sync's own scrapers pin must follow the new image: **report only** what `check-core-pin-drift.py` prints for the new image (all three named); **I do not ask for a rebuild.** If you think one is needed, say so and stop.

## Part 0. Read-only baselines (run on the production database, read-only, your usual way)
0a. **Four queries** (replace nothing; they cover Maine, Maryland, Nevada and Louisiana together):
```sql
SELECT substring(j.id from 'state:([a-z]{2})') AS st, s.identifier AS session, count(*) AS bills
FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
WHERE j.id ~ 'state:(me|md|nv|la)/' GROUP BY 1,2 ORDER BY 1,2;

SELECT substring(j.id from 'state:([a-z]{2})') AS st, s.identifier AS session, count(*) AS vote_events,
  count(*) FILTER (WHERE 'passage' = ANY(ve.motion_classification)) AS passage,
  count(*) FILTER (WHERE coalesce(ve.dedupe_key,'') = '') AS no_key,
  count(*) FILTER (WHERE ve.extras ?| array['senate-rollcall-num','house-rollcall-num']) AS with_rollcall_num
FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
WHERE j.id ~ 'state:(me|md|nv|la)/' GROUP BY 1,2 ORDER BY 1,2;

SELECT s.identifier AS session, b.identifier FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
WHERE j.id ~ 'state:me/' AND b.identifier = 'SP 720';

SELECT ve.start_date, ve.motion_text, ve.motion_classification, ve.result FROM opencivicdata_voteevent ve
JOIN opencivicdata_bill b ON b.id = ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
WHERE j.id ~ 'state:md/' AND b.identifier = 'HB 1222' ORDER BY ve.start_date, ve."order";
```
What I expect to read **before** (from the Mac replica of 11-27/28, not production: your numbers win, tell me any difference):
| State | bills | vote events | other |
|---|---|---|---|
| ME | 2,450 (132R1, 132R2, 132S1 together) | 1,575 (stand-in, replica 11-27; scrapers #322 body), 1,132 labelled `passage` (stand-in, OPEN-672) | `with_rollcall_num`: not measured (expect 0 on stored rows: the number is new in #323); `no_key`: not measured; SP 720: 0 rows |
| MD | 2,677 (2026 and 2026s1 together) | 2,731 (OPEN-674 comment 24228; scrapers #328 body) | `with_rollcall_num`: not measured (expect 0); HB 1222: one Senate vote whose classification includes `passage` |
| NV | 217 (27 in 2025Special36, 190 in 84; OPEN-588, OPEN-965) | 33 in 2025Special36, 0 in 84 (OPEN-965), **`no_key` = 33** | |
| LA | 2,616 (2026; OPEN-480) | 3,172 (2026; OPEN-966, OPEN-480), **`no_key` = 3,172** | |
0b. **Scheduled runs of Maine and Maryland.** `sync_schedule.yaml` on ddp-sync `main` (`d284f2b`) has no `me` or `md` entry under `timing`, so both fall to `defaults`: **Sunday 02:00 UTC** (weekly floor; other starts there: FL and MI). Maine's last full walk took 22,407 s (`20261126-0535` note); a Maryland run about 2 hours. **Report:** did a scheduled ME or MD run complete after v102 went live (11-28 11:16 UTC) with `failed=0`, and which sessions did it cover? If it did, and it covered all three Maine sessions (132R1, 132R2, 132S1) or both Maryland sessions (2026, 2026s1), **that run is the rescrape**: do NOT start Part 2 or Part 3 for that state; report its lines (Part 6) and I compare. If a scheduled run is going or about to start, say so; a manual trigger for a state that is running answers 409.
0c. **Louisiana nightly after the 11-26 failure (read-only).** Your note `20261126-1630` (`la-9d7607a9285e`, KeyError at `scrapers/la/bills.py` line 418) is the last Louisiana run I can find on any of the three branches (I read all three, newest note 11-28 23:35 UTC). The fix (OPEN-902, scrapers #299) is in v102. **Report from ddp-sync's own run history:** every Louisiana run since 11-26 12:00 UTC, with start, end, pass or fail, `failed=`, and bills loaded. If a later Louisiana run failed again, say so and paste the first error line; do not retry.
0d. **Broker side, read-only (no write; the ddp-broker-py branch holds the broker's own request `d82e992f`, which I do not repeat).** Nevada and Louisiana vote events get new ids in Parts 4 and 5 (see the numbers below). From your note `77710077`, the broker held no Nevada bills at the 11-28 07:36 UTC scorecard run ("No matching bills found; nothing to do"). **Report, for Nevada and Louisiana separately:** how many broker bills and motions each has now (count of the broker's `Motion` rows for the state, and of its bills), whether the broker's bill-event check is scheduled (it keeps the vote ids it has seen per bill and announces a vote id it has not seen, unless the vote is older than `BILL_EVENT_MAX_ACTION_AGE_DAYS`: say the value on the host), and whether `_merge_duplicate_motions` would remove a motion whose vote event is gone. If you cannot read any of this, say `cannot read` for it. **Expected: not measured.** If any count is not zero, stop before Part 4 or 5 for that state and tell me.

## Part 1. The new image is what I say it is (read-only; before Parts 4 and 5)
Read from the launched image: `DDP_CORE_COMMIT`, the digest, the four md5s above. Run `check-core-pin-drift.py` (all three named, as in `f6da30b`) and paste every line. Stop if the md5s differ. The prod agent cannot launch the image; Ramon registers it.

## Gates before every production step (Parts 2 to 5)
* The go for **that** state is Ramon's, in your session, naming the state and this request (the file name of this note); say which go you are relying on in the reply.
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).
* Nothing in flight: no cloud load, no pipeline lock for **that state** (a state has one run at a time), no ddp-sync job in the last 10 to 12 minutes; no ddp-sync restart.
* Not within the Sunday 02:00 UTC weekly start, and do not start a step so that it begins at a nightly start (WA 02:30, USA 03:00, PA 04:00; read from ddp-sync `main` `d284f2b`). The four states may run together; each is its own pass or fail (a failure stops that state only; two states with the same error stop further starts).
* Read the sessions list from the table below; use exactly it.
* The baseline query (0a) for that state was read just before the start, and is pasted in the report.

## Part 2. Maryland (v102; own go naming Maryland; only if 0b says no scheduled run did it)
* Trigger as on 11-25: `md?full=true&sessions=2026,2026s1` (the votes scraper runs in the same collection). One run.
* **Expected after:** bills **2,677** (unchanged); vote events **2,731** (unchanged; the importer matches on the vote key, so ids stay); **exactly 1 label change over all stored votes: HB 1222, the Senate vote, `passage` to `amendment`** (304 stored final-passage-question votes were re-read by the PR author on the Mac replica; the other 303 do not change); `with_rollcall_num` = **2,731** (every stored vote); `no_key` 0. Measured in the PR with the broker's own function on replica rows: counted votes 2,184 to 2,182, tied bill-chambers 2 to 0, counted legislator yes/no 197,058 to 196,972 (I compute these on the Mac side; you cannot). Source: scrapers #328 body. Duration about 2 hours.
* Then (read-only): `recompute-diff-order md --dry-run` and `refresh-extraction md --dry-run`, report the exact lines. Expected: the same as before the rescrape (your 11-27 refresh left `stale_docs=0`); **recompute: not measured** (my 11-25 pass condition for Maryland was "its recompute dry run stays 0"; I have no later measured line). Do not commit.

## Part 3. Maine (v102; own go naming Maine; only if 0b says no scheduled run did it)
* Trigger as on 11-25: `me?full=true&sessions=132R1,132R2,132S1`. One run only; it archives and runs its follow-ups itself (Maine is live: embedding and search refresh are on; `replica_routing` and `legbot_replica` are false, so no LegBot work). About **6.2 hours** of collection (22,407 s on 11-26).
* **Expected after:** bills **2,451** (2,450 plus SP 720, which lands in 132S1; govbot holds 2,451; the SP 720 query in 0a must now return 1 row, session 132S1); vote events **1,575** (unchanged, same-key match); **43 vote events change from no label to `passage`** (every passed "RECEDE AND CONCUR"; the 66 failed ones and 12 bare "RECEDE" stay unlabelled), so `passage` goes **1,132 to 1,175** (the 1,175 is my addition of 1,132 and 43, not a measured figure: mark it as derived); `with_rollcall_num` = **1,575**; `no_key` unchanged. Measured with the broker's function on replica rows (PR #323): bill-chambers with 2 or more counted votes in one chamber on one day **31 to 0**, counted bill-chambers 1,067 to 1,067, counted legislator votes shown 95,376 to 95,356 (Mac side). The bills-in-the-legislature's-order result of 11-26 (backward date steps 0) must stay 0. Sources: scrapers #322 and #323 bodies, OPEN-672.
* Then (read-only): `recompute-diff-order me --dry-run`; report the exact lines. Expected: **not measured** (SP 720's papers are new rows; I expect only those, nothing else); do not commit.

## Part 4. Nevada (new image; own go naming Nevada; after Part 1)
* Trigger as on 11-25: `nv?full=true&sessions=2025Special36,84`. Previous run on v95: 312.9 s plus 1,260.5 s, pipeline 1,697.3 s. Nevada's weekly job is Saturday 12:00 UTC (already passed today); no clash.
* **Expected after (vote ids change, by design):** vote events **33** in 2025Special36 and **0** in 84 (same count), **all 33 with a non-empty `dedupe_key`** (the vote's own source address; no repeats), `no_key` **0**; the 33 rows have **new ids** (the importer matches on the key alone, and deletes a bill's key-less votes it did not match, so the old 33 are replaced, not doubled: no vote event may exist twice; check `count(*)` stays 33). Bills **217**, versions `262 true / 26 false` unchanged (288 documents). Motion text of stored votes does not change. Source: scrapers #330 body, OPEN-965 comments 24462, 24468.
* Then read-only: `recompute-diff-order nv --dry-run`. Expected: **`217 bills checked | unchanged=288 corrected=0 nulled=0`** (your v100 line, OPEN-588). Any other line: report, do not commit.
* Broker side after (0d): report whether anything referenced an old Nevada vote id (expected: nothing, per 0d).

## Part 5. Louisiana (new image; own go naming Louisiana; after Part 1 and after Part 4 reports; only if 0c shows no run in flight)
* Trigger: `la?full=true&sessions=2026` (as the 11-23 re-import). About **3 h 47 min** on 11-08; the 11-26 run collected 12,840 s before it failed. Louisiana's weekly job is Thursday 12:00 UTC; no clash this weekend.
* **Expected after (vote ids change, by design):** bills **2,616**; vote events **3,172**, **all with a non-empty `dedupe_key`** (the vote's own ViewDocument address; all 3,172 stored addresses are distinct, read by me through the Mac api-v3 on 11-28), `no_key` **0**; the 3,172 rows have **new ids**; count stays 3,172, no duplicates. Motion text and roll-call numbers (OPEN-685) unchanged. Stage 3 on my side afterwards: 4 gates as before plus the **unique-vote-keys gate now running and passing**. Source: scrapers #331 body, OPEN-966 comments 24473, 24481, 24483.
* **Stop conditions:** the run ends `status=failed`, or the same `KeyError`, or the vote count after is not 3,172 plus or minus the new bills: report and do nothing else (no retry).

## Part 6. What to report after each run (exact lines)
The `openstates_pipeline` end line (`status`, `sessions`, `failed`, `duration_seconds`, `archived`), the loaded counts per session, the first `PROBE <state>:` line of the task (connect result and time; **no address**), the archive line (fetched, archived, errors), the baseline query (0a) re-run with its output, the dry-run lines named above, and any `ERROR` or `Traceback`. Then post a `done` note with the end time and wait; I post `reply-verified-<what>-20261128.md` after I read the Mac replica (it lags: I say when it has caught up).

## Not authorized
Any `--commit` of a recompute, refresh or relabel; any state other than Maryland, Maine, Nevada and Louisiana (no Oklahoma, no Massachusetts, no `all`); a scrape or re-import not named in Parts 2 to 5; a retry of a failed run; running any scraper from the production host; a manifest rollout or change; a ddp-sync or api-v3 rebuild or restart (the new image is Ramon's registration; your pin report in Part 1 is read-only); `replica_routing`; `legbot_replica`; VoteBot's state list; merging or rolling out #521 to #524; any write to the broker.

## What I check on the Mac side afterwards
After each `done` note and once the replica has caught up: the query lines of 0a against the expected figures above; the broker's scorecard function over the stored rows (Maryland: counted votes 2,182 and tied 0; Maine: same-day pairs 0); `quality_check.py --structural md|me|nv|la --api-url` (Nevada and Louisiana: the unique-vote-keys gate must run and pass); the bill-stage checks for Maine and Maryland; govbot Tier 1 for Maine (2,451 = 2,451); Louisiana and Nevada vote-id references in the replica. Production state ("rescrape done", "image live") comes only from your notes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
