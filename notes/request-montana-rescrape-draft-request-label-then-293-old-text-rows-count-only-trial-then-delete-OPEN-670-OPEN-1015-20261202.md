# REQUEST (NOT A GO): Montana rescrape on the current image, then a count-only trial of the 293 old text rows, then their deletion, then the one-week soak. 2026-12-02 (Mac side, Onboard New States; OPEN-670, OPEN-1015)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words (his pop-up answer of 12-02 was "Rescrape now, clean up carefully (Recommended)"). Nothing below is run until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (baselines, the revision and the gates). Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (the rescrape), then Part 2 (read-only checks of the result), then Part 3 (a count-only trial, read-only, no delete). Stop after Part 3 and report.
3. **Part 4 (the delete) holds until a SECOND note from me, `reply-verified-montana-trial-...`, names the trial numbers as matched.** Do not run Part 4 on Part 1's go alone; the go must also cover it in Ramon's words (the Project Manager decides that).

## Why (plain words)
* **Rescrape (OPEN-1015):** 2,235 of Montana's 2,310 stored 2027 items are legislative draft requests (LC numbers, no bill number yet). They are stored today as plain `bill` with chamber `legislature`. The fix labels them `draft request` and leaves the 75 numbered bills as `bill`. It reaches stored data only when Montana is scraped again. Ramon 11-29: "keep them, do not ignore them". Nothing is skipped or deleted by this step.
* **Clean-up (Ramon 12-02):** 293 old text rows (named by file, like `HB0017_1.pdf` or `LC0512.pdf`, written before the scraper named versions by stage, OPEN-801) sit beside the properly named text rows of the same bills. Delete them only after a count-only trial matches the numbers below.
* **Soak:** Ramon kept the one-week soak: Montana stays `status: scraping` and gets no switch-on until one weekly cycle after this has completed with `failed=0`.

## The code (checked by me from git, not from a prod note)
* Use the latest registered `ddp-scrapers` revision (v119 = `ddp-scrapers:121` per the Project Manager; the proof read is my request `6e9b3fa`, not yet answered when I wrote this). **Every image from v117 on carries both pieces**: scrapers #347 (`fefd7f50`) is an ancestor of `2ac6a2717c` (v117) and of `f9707f439` (v119); core #209 (`60c1851f3687f2385690028baad92e9ea2f2febc`, the `draft request` label in core's closed list) is an ancestor of core `1a9c27285c` (v117) and of `034a1d5c` (the core ddp-sync was rebuilt at). Without core #209 the strict import fails on Montana's first draft, so **report the launched task's revision and, if you can read it, its core commit**; if the task runs a revision older than v117 (`ddp-scrapers:119`), stop before triggering.
* Montana is **not** on the Fargate loader; its load imports inside ddp-sync's container (core `034a1d5c`, which has #209).
* api-v3 #83 puts `draft request` on the not-a-bill list so drafts are not scored or counted as bills. **Report read-only whether the live EC2 api-v3 contains `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` (#83).** It does not gate the rescrape.

## Part 0. Read-only, now
0a. **Baseline on the production database** (read-only):
```sql
SELECT s.identifier, b.classification::text, count(*) FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:mt/%' GROUP BY 1,2 ORDER BY 1,2;

SELECT count(*) FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:mt/%';

SELECT count(*) total,
  count(*) FILTER (WHERE d.version_note ~ '\.pdf$') file_named,
  count(*) FILTER (WHERE d.version_note !~ '\.pdf$') stage_named
FROM ddp_bill_version_document d
WHERE d.bill_id IN (SELECT b.id FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:mt/%');
```
**What I read on the Mac replica today (12-02, not production; your numbers win, tell me any difference):** session 2027: `{bill}` 2,308 and `{"joint resolution"}` 2; no `draft request` anywhere; vote events 0 (your 11-30 read: bills 2,310, vote events 0); `ddp_bill_version_document` for Montana bills: total 648, file-named 294, stage-named 354 (the 294 file-named rows are all `is_bill_version = true`, all archived, all created 2026-11-23). Montana `opencivicdata_billversion`: 355 rows, one of them file-named (`LC0858.pdf`).
0b. **Gates** (all must hold before Part 1; say which fail):
* Nothing in flight for Montana (a state has one run at a time; a manual trigger while it runs answers 409) and no ddp-sync job in the last 10 to 12 minutes; no ddp-sync restart.
* **Not within Sunday 02:00 UTC** (the weekly start; Montana has no timing entry, so it runs weekly Sunday 02:00) and not so that it overlaps a nightly start (WA 02:30, USA 03:00, PA 04:00; confirm in ddp-sync `main`).
* **One heavy load at a time** (your `df508b7` rule): no other state's first load or rescrape load running (Minnesota's first load has its own go `64ff6c8`; do not overlap it).
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. The rescrape (a production step: only under a go naming this note)
* Trigger as on 11-24: `POST /ddp-sync/v1/trigger/openstates-scrape/mt?full=true&sessions=2027` (one run; Montana's scraper does not accept `start=`, so it is a full walk of the session; it archives and runs its follow-ups itself: archive on, people refresh on; `replica_routing` and `legbot_replica` are false, so no LegBot work).
* The earlier runs (`mt-9bbf779af061`, then the re-import `mt-da06a3dfea66` on rev 86) are the only timings I have; **report this run's start, end and pipeline time**.
* Do not run it for any other session (2025 is deliberately not loaded, Ramon 11-23) and do not pass `all`.

## Part 2. What I expect after the rescrape (run the same three queries; paste the lines)
| Item | Before (Mac replica 12-02) | Expected after |
|---|---|---|
| 2027 items labelled `draft request` | 0 | **about 2,235** (more if new draft requests were filed since 11-29; it must never be below 2,235) |
| 2027 numbered items | 2,308 `bill` (includes all drafts), 2 `joint resolution` | **about 73 `bill` and 2 `joint resolution`** (75 numbered: upper 41, lower 34) |
| Items still labelled `bill` with chamber `legislature` | 2,235 | **0** (any such row is a stale row the rescrape did not reach: list them, do not touch them) |
| Vote events | 0 | 0 (2027 is pre-filing; any vote event is a surprise: stop and tell me) |
| Bills in total | 2,310 | the same or a few higher (new draft requests); fewer is a stop |
| File-named text rows | 294 | **294 (unchanged: the rescrape neither writes nor deletes them)**; stage-named rows 354 or a few higher |
Then (read-only): `recompute-diff-order mt --dry-run` and `refresh-extraction mt --dry-run`; paste the exact lines; do not commit. **Not measured on my side: I expect no change**; if the dry run lists documents it did not list on 11-25 (second dry run 0), say so.
**Mac side, mine, after your report:** the same counts on the replica after the next replication, and `validate_bill_stages --jurisdictions mt` through the Mac api-v3.

## Part 3. The count-only trial of the 293 rows (read-only; after Part 2 looks right)
Run these `SELECT`s only; **no `DELETE`, no `UPDATE`**. The candidates are Montana text rows named by file whose bill also has a properly named text row.
```sql
WITH mt AS (SELECT b.id FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:mt/%'),
cand AS (
  SELECT d.* FROM ddp_bill_version_document d
  WHERE d.bill_id IN (SELECT id FROM mt) AND d.version_note ~ '\.pdf$'
    AND EXISTS (SELECT 1 FROM ddp_bill_version_document o
                WHERE o.bill_id=d.bill_id AND o.id<>d.id AND o.version_note !~ '\.pdf$'))
SELECT count(*) candidates,
       count(DISTINCT bill_id) bills,
       count(*) FILTER (WHERE version_note ~ '^LC') lc_named,
       count(*) FILTER (WHERE version_note !~ '^LC') hb_sb_named,
       count(*) FILTER (WHERE is_bill_version) is_bill_version,
       count(*) FILTER (WHERE archive_location IS NOT NULL) archived,
       count(*) FILTER (WHERE diff_from_previous_version IS NOT NULL) with_diff,
       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM ddp_bill_version_document x WHERE x.diff_baseline_id=cand.id)) used_as_baseline,
       count(*) FILTER (WHERE source_url IN (SELECT o.source_url FROM ddp_bill_version_document o WHERE o.bill_id=cand.bill_id AND o.id<>cand.id AND o.version_note !~ '\.pdf$')) same_address_as_a_sibling
FROM cand;

-- the file-named rows that must NOT be candidates (must return exactly one row: LC0858.pdf on LC 858)
SELECT d.version_note, (SELECT identifier FROM opencivicdata_bill b WHERE b.id=d.bill_id)
FROM ddp_bill_version_document d
WHERE d.bill_id IN (SELECT b.id FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id WHERE s.jurisdiction_id LIKE '%state:mt/%')
  AND d.version_note ~ '\.pdf$'
  AND NOT EXISTS (SELECT 1 FROM ddp_bill_version_document o WHERE o.bill_id=d.bill_id AND o.id<>d.id AND o.version_note !~ '\.pdf$');
```
**What must match before any delete (my Mac-replica reads of 12-02; your numbers must equal them, or stop and tell me which differ):**
* `candidates` = **293**, on **293 bills**: `lc_named` **234**, `hb_sb_named` **59** (the replica holds 294 file-named rows: 235 LC-named and 59 HB/SB-named; the one LC-named row without a properly named sibling is excluded, so 234 + 59 = 293).
* `is_bill_version` = 293, `archived` = 293, `with_diff` = **0**, `used_as_baseline` = **0**, `same_address_as_a_sibling` = **293**.
* The second query returns **exactly one row: `LC0858.pdf` on `LC 858`** (the replaced draft hidden by OPEN-861; it is that bill's only text, so it stays).
* No foreign key points at `ddp_bill_version_document` (my read of `pg_constraint` on the replica: none); paste the same query's answer from production.
* `opencivicdata_billversion` is not touched (its one file-named row is `LC0858.pdf`, which stays).
If the Part 2 rescrape changed these counts (new text, a bill gaining a stage-named row), say exactly how; I will name the new expected numbers in the `reply-verified` note before any delete.
**The archive objects (S3) are not touched by any step here.** Only database rows are in scope.

## Part 4. The delete (HOLDS until my `reply-verified-montana-trial-` note and a go that covers it)
* In one transaction on the production database: first export the 293 candidate rows (every column, `raw_text` included) to a file on the prod host (not committed, not pasted; keep it until Ramon says it can go), then `DELETE FROM ddp_bill_version_document WHERE id IN (<the ids of the candidate query>)`; **commit only if the deleted-row count equals the trial's `candidates` exactly (293)**, otherwise `ROLLBACK` and report.
* Then re-run the trial query: `candidates` must be **0** and the second query still the one `LC0858.pdf` row.
* Afterwards (mine, from the Mac): the stage check; "versions with no stage" must stay at 1 of 301 or better (the LC0858 row).

## Stop conditions (stop, write nothing more, report)
A task on a revision older than v117 (119); any `failed` above 0; a run that fails the strict import (the error mentions `draft request`); a vote event appears; the 2027 bill count drops; any Part 3 number differs from the list above; a second Montana run starts; another heavy load starts; the host is unreachable. Do not retry a failed run; do not trigger a second scrape.

## Rollback
* **Rescrape:** the labels cannot be un-written except by another scrape on an older image, which is not wanted; the only rollback of the data is the RDS restore point you recorded in Part 0 (Ramon's call, not yours). Nothing else in the database is written by Part 1.
* **Delete:** re-insert the rows from the exported file in one transaction (same ids), then re-run the trial. Archive objects were never touched.

## The soak (Ramon: "keep the one-week soak")
After Part 2 is clean, Montana stays `scraping`. The soak week ends after **one scheduled weekly Sunday 02:00 UTC cycle completes with `failed=0`** (the first is Sunday 2026-12-06 02:00 UTC, which also shows whether a later scrape keeps the labels); I read your per-cycle note and post on OPEN-670. **No** `replica_routing`, `legbot_replica`, `status: live`, wave 6 go or scorecard switch comes from this note; each needs its own go.

## Not authorized
Any other state; any session other than 2027; `all`; a refresh; any delete beyond Part 4's exact rows and only after my note; any archive-object (S3) change; `replica_routing`; `legbot_replica`; the manifest rollout; any broker write; a ddp-sync restart or rebuild; any other recompute commit.

## What I did not verify
Production counts (everything above is from the Mac replica); this run's duration; whether api-v3 #83 is live; that no other merge changes Montana's scraper before the run; the launched revision.

Tickets: OPEN-670, OPEN-1015, OPEN-801, OPEN-861; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
