# REQUEST (NOT A GO): Iowa, read what the 11-29 weekly run already loaded, then (only if needed) a small re-import on v119, a count-only look at two stale vote rows, and the eligibility re-measure. 2026-12-02 (Mac side, Onboard New States; OPEN-951, OPEN-673)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words. Nothing in Parts 1 to 3 is run until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (production counts, the six unnumbered votes, which run and which image last loaded Iowa). Paste the exact lines.
2. **Only under a go naming this note, and only if Part 0 says so:** Part 1 (a re-import).
3. **Read-only, same go:** Part 2 (count-only look at two stale rows). **There is no delete in this note.**
4. After Part 0 (and Part 1 if it runs) I do the eligibility re-measure on the Mac side (Part 3).

## Why (plain words)
* **Ramon, 12-02:** the five Iowa bills whose original bill has no passing vote (SF 2464, HF 1040, HF 583: withdrawn, a substitute bill carried the vote; SF 629 and HF 985: the legislature's history page mixes two bills) are **not data faults**; no rule credits the withdrawn original (OPEN-951 waiver). So the waived cases need nothing from you.
* **The two real scraper fixes are merged:** scrapers #326 (`978a3832`, a roll call whose question prints the wrong file type is filed under the file in hand: HF 593/SF 593, HF 639/SF 639, HF 2480/SF 2480) and #327 (`31629434`, each roll call keeps its journal page as `senate-rollcall-num` / `house-rollcall-num`, so same-day votes such as SF 660's 43-0 then 39-0 can be ordered). Ramon's earlier hold (your notes: "Ramon holds Iowa until OPEN-951 is live and HF 593, HF 639, HF 2480 re-check clean") still stands until the numbers below are read.
* **What the Mac replica already shows (read 12-02; the replica's last Iowa write was 11-29 13:43 UTC, so the 11-29 weekly run, the one your 02:42 restart resumed, seems to have loaded on code with #326 and #327):** 1,410 of 1,416 Iowa vote events carry a page number; SF 593 now holds its House 89-0 (2025-05-12, `house-rollcall-num` 1139); SF 639 holds its House 79-6 (2026-05-02, 1102); SF 660's two votes carry 1033 and 1038. **That means a full Iowa re-import may not be needed at all.** Production may differ from the replica: Part 0 decides.

## The code (checked by me from git)
* #326 (`978a3832b826c59cedaca647623cfcb414ad5bd1`) and #327 (`31629434565cf1128c2c2d0273b5c76f2755d655`) are ancestors of scrapers `dbe656d5` (v116), `2ac6a2717c` (v117) and `f9707f439` (v119), and of `d695c16a` (v102) and `90c75965`/`c9b345c7` (v103/v105 refs). **Any image from v102 on carries both.** The latest registered revision (v119 = `ddp-scrapers:121` per the Project Manager; the proof read is my request `6e9b3fa`, not yet answered when I wrote this) is the one to use; if the launched task runs a revision older than v102's, stop.
* Iowa is **not** on the Fargate loader (`load_on_fargate: false` in the manifest): the load imports inside ddp-sync's container (core `034a1d5c` after the 12-01 rebuild). Iowa's manifest entry: `status: scraping`, archive on, people refresh on, `replica_routing` false, `legbot_replica` false, WAF profile none. Iowa has no ddp-sync timing entry, so it runs weekly Sunday 02:00 UTC.
* Session rows: your 12-01 note (`interim-status-of-the-open-states-requests-after-the-broker-release-20261201`, line "session rows for GA OK MT HI ME MD MS IA") says the Iowa rows were created; I did not re-read the broker. Iowa's data holds exactly the sessions `2025`, `2026`, `2026s1` (your 11-26 note; the four other Iowa sessions are empty).

## Part 0. Read-only, now
0a. **Production database (read-only):**
```sql
SELECT s.identifier, count(*) AS bills FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%' GROUP BY 1 ORDER BY 1;

SELECT s.identifier, count(*) AS vote_events,
  count(*) FILTER (WHERE ve.extras ?| array['senate-rollcall-num','house-rollcall-num']) AS with_page_number,
  count(*) FILTER (WHERE 'passage' = ANY(ve.motion_classification)) AS passage,
  count(DISTINCT ve.dedupe_key) AS distinct_keys
FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%' GROUP BY 1 ORDER BY 1;

-- every vote event WITHOUT a page number (my replica read: exactly 6)
SELECT b.identifier, s.identifier AS session, ve.start_date::date, left(ve.motion_text,45), ve.motion_classification::text,
  (SELECT string_agg(c.option||'='||c.value, ',') FROM opencivicdata_votecount c WHERE c.vote_event_id=ve.id)
FROM opencivicdata_voteevent ve
JOIN opencivicdata_bill b ON b.id=ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%'
  AND NOT (ve.extras ?| array['senate-rollcall-num','house-rollcall-num'])
ORDER BY 1,3;

-- the corrected bills
SELECT b.identifier, s.identifier AS session, ve.start_date::date, left(ve.motion_text,40), ve.motion_classification::text, ve.extras::text
FROM opencivicdata_voteevent ve JOIN opencivicdata_bill b ON b.id=ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%' AND b.identifier IN ('HF 593','SF 593','HF 639','SF 639','HF 2480','SF 2480','SF 660')
ORDER BY 1,3;
```
**What I read on the Mac replica (12-02; yours win, tell me any difference):**
| Item | Replica |
|---|---|
| Bills | 2025: 2,366; 2026: 1,916; 2026s1: 7 |
| Vote events (with a page number) | 2025: 669 (668); 2026: 743 (742); 2026s1: 4 (0); **total 1,416 (1,410), 1,416 distinct keys** |
| Passage-labelled events | 1,188 (2025: 565, 2026: 621, 2026s1: 2) |
| The 6 without a page number | **HF 593 House 2025-05-12, "Shall the bill pass?", passage, 89-0 (a stale row: the legislature's 96-0 of 2025-03-26 is HF 825's vote, stored on HF 825 with number 824); HF 2480 House 2026-05-02, "amendment H-8468", amendment, 28-57 (stale: the same vote now sits on SF 2480 with number 1099); HF 2801 2026s1 2026-10-02 passage 28-19 and 75-17; SF 2508 2026s1 2026-10-02 amendments S-5261 and S-5262 (16-29 each)** |
| The corrected bills | SF 593: Senate 619 (2025-03-24), House 1139 (2025-05-12), Senate 1019 (2025-05-14). SF 639: Senate 903 (2025-04-28), Senate 986 and House 1102 (2026-05-02), amendment H-8456 House 1101. HF 639: House 841 (2025-03-26, own 85-10) and Senate 971 (2025-05-12); **no 2026-05-02 House 79-6 row on HF 639 any more**. SF 660: 1033 (43-0), 1038 (39-0 "Shall the bill pass? #2"), House 1212 |
0b. **Which run and which image last loaded Iowa, read from ddp-sync's own log:** every Iowa run since 11-27 21:23 UTC (the #326/#327 merge): run id, start, end, pass or fail, `failed=`, sessions covered, bills loaded, and the launched task's `ddp-scrapers` revision (and image tag if readable). **I believe the 11-29 02:00 weekly job (resumed after the 02:42 restart) is the one; say if not.** If no Iowa run has loaded since 11-27 21:23 UTC, say so: then the replica's page numbers came from something else and I need to know what.
0c. **Gates** (all must hold before Part 1; say which fail): nothing in flight for Iowa (a state has one run at a time; a manual trigger while it runs answers 409) and no ddp-sync job in the last 10 to 12 minutes; no ddp-sync restart; **not within Sunday 02:00 UTC** (Iowa's own weekly start) and not so that it overlaps a nightly start (WA 02:30, USA 03:00, PA 04:00; confirm in ddp-sync `main`); **one heavy load at a time** (your `df508b7` rule; Minnesota's first load has its own go `64ff6c8`, do not overlap); record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. A re-import (a production step: only under a go naming this note; only if Part 0 says it is needed)
Decide from Part 0 and say which case you are in before you trigger anything:
* **Case A (my expectation): production already carries the page numbers on 2025 and 2026** (Part 0a shows the same shape as the replica: 668 of 669 and 742 of 743). **Then NO re-import of 2025 or 2026.** The only unnumbered rows besides the two stale ones are the four special-session votes, which were loaded on 11-26 (v97) before #327; **optional, small: `POST /ddp-sync/v1/trigger/openstates-scrape/ia?full=true&sessions=2026s1`** (7 bills; the 11-26 run `ia-eb086dbc03e2` collected for about 1 h 8 min). **Expected after:** bills 7, vote events 4 (same count; the key is the same, so ids stay), **4 of 4 with a page number**, no new rows.
* **Case B: production lacks the page numbers on 2025 or 2026** (the replica's picture is not production's). Then, one run, regular sessions only: `ia?full=true&sessions=2025,2026` (regular and special sessions stay separate, Ramon 11-21; the special session is Case A's own run). Earlier Iowa timings: `ia-7cd1e13ac328` (2026, rev 90) collected 11,009.9 s (about 3 h 3 min) and loaded in about 3.6 min; **report this run's start, end and pipeline time**. **Expected after:** bills 2025 2,366 and 2026 1,916 (or a few higher: the site changes), vote events 669 and 743 (the same or a few higher), `with_page_number` equal to vote events except the stale rows below, `distinct_keys` equal to vote events, passage-labelled 565 and 621. A re-import does **not** remove the two stale rows (the replica shows they survived the 11-29 load).
* One run only; do not pass `all`; do not run any other state; any `failed` above 0 stops it (no retry).

## Part 2. The two stale rows: count-only look (read-only; NO delete in this note)
HF 593's House 89-0 of 2025-05-12 and HF 2480's amendment H-8468 (28-57, 2026-05-02) are old misfiled rows: the same votes now sit correctly on SF 593 and SF 2480 and **the HF 593 row still counts as that bill's passage vote** (it would show on a scorecard as HF 593's House passage, which the legislature says was HF 825's vote). **Ramon's 12-02 answer waives the other five cases; it does not say anything about deleting these two.** A removal needs its own word from him and a tool built on the `fix-open433-az-stale-empty-vote-events.py` pattern (`--session`, `--expect-events`, `--save-dir`); neither exists. So here, read-only only:
```sql
SELECT ve.id, b.identifier, s.identifier AS session, ve.start_date::date, left(ve.motion_text,40), ve.dedupe_key,
  (SELECT count(*) FROM opencivicdata_personvote p WHERE p.vote_event_id=ve.id) AS voters
FROM opencivicdata_voteevent ve JOIN opencivicdata_bill b ON b.id=ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%'
  AND ((b.identifier='HF 593' AND s.identifier='2025' AND ve.start_date::date='2025-05-12')
    OR (b.identifier='HF 2480' AND s.identifier='2026' AND ve.start_date::date='2026-05-02' AND ve.motion_text LIKE '%H-8468%'));
```
Paste both rows (ids, key, voters). **Expected: exactly 2 rows** (HF 593: 100 voters, 89 yes and 11 absent; HF 2480: 100 voters, 28 yes, 57 no, 15 absent; counts from the replica). Also say whether the broker holds a `Motion` for either (read-only count of motions on Iowa bills HF 593 and HF 2480; expected 0, since Iowa has no switch-on).

## Part 3. The eligibility re-measure (mine, on the Mac; no action from you)
After Part 0 (and Part 1 and the next replication, if Part 1 ran): the broker's `compute_eligibility_from_vote_events` over the replica's Iowa votes (counted bill-chambers, counted legislator votes, vote shown), compared with BROKER-632's first measurement (1,414 events on 670 bills at the time; 1,042 bill-chambers with a "Passed House/Senate" action, 1,034 matching); the HF 593, HF 639 and HF 2480 re-check; and SF 660's two same-day votes now ordered by page. Posted on OPEN-951 and OPEN-673. **Not measured yet; not a go for anything.** Iowa has no tracked bills, so no backfill is needed.

## Stop conditions (stop, write nothing more, report)
A task on a revision older than v102's; any `failed` above 0; a vote event count that drops; `distinct_keys` below the vote event count; a second Iowa run starts; another heavy load starts; the host is unreachable; Part 0 or Part 2 returns a different number from the one named. Do not retry a failed run; do not trigger a second scrape.

## Rollback
Part 1 writes only through the normal importer (same keys, same ids): there is no row to undo; the only rollback of the data is the RDS restore point you recorded in Part 0 (Ramon's call, not yours). Parts 0, 2 and 3 write nothing.

## Not authorized
Any other state; `all`; any Iowa session not named; **any delete or update of any vote row (the two stale rows included)**; any recompute commit; `replica_routing`; `legbot_replica`; the manifest rollout; any broker write; a ddp-sync restart or rebuild; any S3 change; `status: live`.

## What I did not verify
Production counts (everything above is from the Mac replica, last Iowa write 11-29 13:43 UTC); which run and image loaded the page numbers (my reading is the 11-29 weekly job; I did not read ddp-sync's log); that the broker's bill-event check and order reader treat the page key for Iowa the way they do for other states; the 12-01 session-row creation (read from your note, not the broker); that nothing else merges to Iowa's scraper before a run; the launched revision.

Tickets: OPEN-951, OPEN-673; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
