# REQUEST (NOT A GO; Part 0 reads only, Parts 1 to 3 each HOLD for Ramon's own go): South Carolina release steps: api-v3 `e2465afe` on core `d8719e90` (OPEN-1498), then `os-text-extract refresh-extraction sc` for the 275 empty "Filed" pages (OPEN-1497). OPEN-976, epic OPEN-146. 2026-12-10, Onboard New States session

**NOT A GO.** This note states no go and quotes none. **It needs Ramon's own go in the prod agent's session** for every write below (Parts 1, 2 and 3b). Part 0 and Part 3a (the dry run) only read. Written by the Onboard New States session.

## What I need from you
1. **Part 0 (read-only, now):** the code proofs, the state of the host, and the baselines. Paste the lines.
2. **Part 1 (a write; HOLDS for a go note naming this file, api-v3 `e2465afe2bb4982124f003d4c6ce6245414d4cd0` and core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`):** rebuild and redeploy api-v3 on the new core. Then stop and wait for my `reply-verified-sc-api-v3`.
3. **Part 2 (ddp-sync, a separate go, conditional):** move ddp-sync's core to the same commit only when the other session's "do not recreate ddp-sync" hold (SYNC-255) is lifted; otherwise skip it and report the drift line.
4. **Part 3a (read-only dry run, now, after Part 0):** `refresh-extraction sc --dry-run`, paste the exact line. **Part 3b (the write; HOLDS for a go note naming this file, South Carolina and the count)**, only after Part 1 is read back as verified.
5. A part holds until the previous part's `reply-verified` is posted. After Part 3b stop until `reply-verified-sc-reextract`.

## Why (plain words)
South Carolina's enacted bills (275 of 4,044 in 2025-2026) have an empty "Filed" page stored, so LegBot skips every enacted bill (OPEN-1497, core #268), and api-v3 hands out no stage, text or comparison for any dated South Carolina version, so LegBot sees one version per bill and writes no "what changed" summary (OPEN-1498, api-v3 #88). Both fixes are merged and reviewed but not live. Part 1 makes the api-v3 fix live. Part 3 writes the 275 re-read pages into the production database (re-read from the archived bytes; never the live site). The South Carolina relabel (148 actions) is already done (your report `1106e7de`) and is not part of this.

## The code (full shas)
* **Core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`** = DDP openstates-core `main` at the merge of #269. It carries #266 (Vermont, `846d3e73`), #267 (Florida, `a3f063f4`), **#268 (South Carolina act-page reader, `23dc4a6701ec08fd8814b5f82d133844992496b6`)** and #269 (California). It is **9 commits above `d24905fecfa8d0318ca403c57a8589009626d354`** (v167's core): `ee6a65fb`, `b8639055`, `846d3e73`, `2a1d1a74`, `a3f063f4`, `564b4da0`, `23dc4a67`, `ca213fc4`, `d8719e90` (4 merges, 5 others; 18 files, tests and fixtures included). The live core is `fcb67055972deb2b5c3d79d3a90373c826267dbc`. `fcb67055` and `d24905fe` are both ancestors of `d8719e90`. **Re-resolve the sha from GitHub before the go; if core `main` has moved, this note is void for Parts 1 and 2** (Part 3 only needs the sha to contain #268).
* **api-v3 `e2465afe2bb4982124f003d4c6ce6245414d4cd0`** = api-v3 `main` at the merge of #88 (OPEN-1498). The host runs `ea56e3b306fe4f756e5e8b65e7101bcd9d1b4cbc` (your report `1106e7de`). `ea56e3b3` is an ancestor; the range holds exactly 3 commits (`5653a8cb`, `f7760e77`, `e2465afe`), one pull request: **expect `git log --first-parent --format='%h %s' ea56e3b3..e2465afe` to print one line, "Merge pull request #88 ..."**. Files: `api/version_text.py` (new), `api/bills.py`, `api/search_projection.py`, and 51 new tests; **anything else in the range is a stop.**
* **Scrapers image v168 (the PM registers it; Ramon builds it; your host cannot read ECS, so quote the PM's note):** ddp-scrapers:165 / ddp-scrapers-db:92 / ddp-scrapers-ca:55 (tag v168, ca-v168; v168 digest sha256:6be401e55c181b509a98265e6470aacaf916158b47c37ea3575b38f95aaaf5c3; the PM's registration note `795fb8d1`, 12-10 16:06 UTC, states core d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f and scrapers 3e1b6a20d64de5a8abc24fb22741b4ec390c0016; previous v167 = 164 / 91 / 54 stays registered; ECS launches the latest active revision, so the next task of every state runs v168). Part 1 needs the image only for the drift check's image side (below); Part 3 does not need the image.

## Part 0 (read-only, now; paste the lines)
0a. **Live records:** `check-core-pin-drift.py --print-image-core` and the containers' records (expected: api-v3 and the ddp-sync loader on `fcb67055`; the registered image on whatever the PM's note says; v167 is `d24905fe`, so the drift check already exits non-zero against the image).
0b. **api-v3 checkout:** `git rev-parse HEAD` (expected `ea56e3b306fe4f756e5e8b65e7101bcd9d1b4cbc`), `git status --short` (expected empty), and after a `git fetch` whether `git cat-file -t e2465afe2bb4982124f003d4c6ce6245414d4cd0` finds it; the one-line history and `git diff --stat ea56e3b3 e2465afe | tail -1` (I expect 4 files in `api/` plus tests; report what it prints).
0c. **Core has the South Carolina rules:** in a throwaway copy made with exactly `git archive d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f openstates` (never `ddp/main`), print `git rev-parse HEAD` or the archive's commit, and prove: `grep -c "TEMPORARY VERSION" openstates/fulltext/sc.py` prints **2**, `grep -c "Text matches printed" openstates/fulltext/sc.py` prints **2**, `grep -n "def document_rank" openstates/ddp_states/sc.py` prints one line (line 110 on the Mac), `grep -c "Introduced, adopted, sent to" openstates/ddp_states/sc.py` prints **3**.
0d. **Gates:** nothing in flight for any state (no scrape, import, archive, load, recompute, people load, rebuild or restart); 0 running scraper tasks you can see; no ddp-sync job in the last 10 to 12 minutes. **Next starts and windows (UTC):** Sunday 12-13 from 02:00 (every weekly state starts), the nightlies WA 02:30, USA 03:00, PA 04:00 (read ddp-sync's live `openstates_scrape.timing`), the weekly 12:00 slots (Mon ma; Tue va ut; Wed az nc; Thu la ne; Fri al ga; Sat nv or), and the California fresh scrape and archive-only run Ramon pre-approved on v168 (do not overlap them with a build or a swap; they are separate runs). South Carolina is weekly (Sunday 02:00 is the default; read whether it has a timing entry). Report the time and what is next.
0e. **Restore point:** record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time).
0f. **Baselines on the production database, exact read-only SQL** (what the Mac replica read on 12-10 at about 16:00 UTC is in the comments; yours win, a different number is a finding, not a fix). First read the exact session identifier as stored: `select identifier, count(*) from opencivicdata_legislativesession s join opencivicdata_bill b on b.legislative_session_id=s.id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:sc/government' group by 1;` (Mac: `2025-2026`, 4,046 bills). Then with `S` = that session:
```sql
-- the "Filed" documents and the empty ones. Mac: Filed | 4044 | 275 is_error | 275 empty | 3735 with a comparison
select d.version_note, count(*), count(*) filter (where d.is_error),
       count(*) filter (where coalesce(length(d.raw_text),0)=0),
       count(*) filter (where d.diff_from_previous_version is not null)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:sc/government' and s.identifier='2025-2026'
  and d.version_note='Filed' group by 1;

-- every South Carolina document in the session. Mac: 10512 | 275 is_error | 275 empty
select count(*), count(*) filter (where d.is_error), count(*) filter (where coalesce(length(d.raw_text),0)=0)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:sc/government' and s.identifier='2025-2026';

-- the fingerprint of everything that must NOT change: every document of every bill whose Filed page is NOT empty
-- (text and comparison). Mac: 8722 documents | 3769 bills | md5 15d63f167981388f4954b5bba7ff25f1
with e as (select bill_id from ddp_bill_version_document
           where version_note='Filed' and is_error and coalesce(length(raw_text),0)=0)
select count(*), count(distinct d.bill_id),
       md5(string_agg(d.id::text||':'||md5(coalesce(d.raw_text,''))||':'||md5(coalesce(d.diff_from_previous_version,'')), ',' order by d.id))
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:sc/government' and s.identifier='2025-2026'
  and d.bill_id not in (select bill_id from e);

-- the 10 enacted-by-veto-override bills are inside the 275 (S 136, S 238, S 623, H 5182, H 3558, H 5164, S 428, S 582, H 4902, H 3969):
select b.identifier, d.is_error, coalesce(length(d.raw_text),0)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:sc/government' and s.identifier='2025-2026'
  and d.version_note='Filed'
  and b.identifier in ('S 136','S 238','S 623','H 5182','H 3558','H 5164','S 428','S 582','H 4902','H 3969') order by 1;  -- expect 10 rows, all true | 0
```
0g. **Before-numbers through the production api-v3 for Part 1's checks** (key from the environment by name, never printed; calls one at a time): `GET /bills/sc/<session>/S%20346?include=versions`, `.../H%204709?...`, `.../S%201162?...`. For each, report the number of versions, how many have `version_stage` "unknown", how many have a link-level `raw_text`, and how many carry `diff_from_previous_version`. **Expected before (Mac api-v3 on the old code, comment 30510): only the "Filed" version carries text and a comparison; the dated versions are "unknown" and carry neither.**

## Part 1 (write; HOLDS for a go naming this file, api-v3 `e2465afe...` and core `d8719e90...`): api-v3 only, in the shape of the `ea56e3b3` release (your report `1106e7de`)
Gates, stop and report on any difference (no automatic rollback): Part 0 lines as expected; nothing in flight; no ddp-sync job in the last 10 to 12 minutes; nothing launching in the next 10 minutes; outside the windows in 0d (api-v3 is down about 7 to 11 s during the swap and the broker reads it; avoid the broker's scorecard build chain, 05:00 to about 07:00 UTC, unless you read that it is safe).
1. **Rollback point:** tag the running api-v3 image `ddp-openstates-api:pre-api-v3-e2465afe` (record its id; it should be `343ec8ef238e`, the image you built for `ea56e3b3`). Record "now" as the restore point.
2. In the api-v3 checkout: `git fetch`, then `git merge --ff-only e2465afe2bb4982124f003d4c6ce6245414d4cd0` (anything but a fast-forward stops the release). Report `git diff --stat` of the move.
3. **Build `api` only** at the new core: `DDP_CORE_SHA=d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` (export it; your last report says the build printed no value line, so also report the core record read from the built image: `/opt/openstates-core/DDP_CORE_COMMIT` or the pip record, expected `d8719e90...`, and `grep -c "def document_rank" openstates/ddp_states/sc.py` inside the image, expected 1). The build imports the app as its last step (OPEN-616).
4. In-flight check right before the swap; then recreate **`api` only** (`up -d --no-deps api`, never a bare `--force-recreate`); `healthz` 200.
5. **Gate:** `python3 check-core-pin-drift.py --image-core d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f --sync-container ddp-sync-ddp-sync-1` and `--container` for each api-v3 container. **Expected: api-v3 `d8719e90`; the image side `d8719e90` once the PM's registration note says so; ddp-sync still `fcb67055` until Part 2.** So the exit is non-zero until Part 2 or the image side moves: **paste the exact lines; the only acceptable mismatch is ddp-sync.** Any other sha is a stop. Do not "fix" it by rebuilding at another sha.
6. **Checks (read-only; names and counts only):** (a) `healthz` 200; no new errors in the api-v3 or broker web logs in the 6 minutes after the swap; (b) the three bills of 0g again: **expected after: S 346 has 5 dated versions plus "Filed", every dated version with a stage (introduced, amendment, amendment, ... , Filed last), a link-level `raw_text` and a comparison (comparison sizes 562 / 13,838 / 17,752 / 33,484 characters as the Mac measured them; production's may differ a little); H 4709: 8 dated versions with stages and text (introduced, amendment x5, chamber_passage x2), "Filed" last and STILL EMPTY (Part 3 fills it); S 1162: the two 04/30/2026 versions have text, the second a 272-character comparison; its "Filed" still empty**; (c) a non-South-Carolina bill's versions JSON unchanged: one bill each for UT, FL, WA before and after (identical); (d) the six `GET /bills ... per_page=1` totals of your 12-10 report (UT 2026 1,016; FL 2026 1,897; WA 2025-2026 3,411) unchanged; (e) the search index: not asked (it fills as bills refresh).
7. **Rollback, only if a gate or check fails:** retag `ddp-openstates-api:pre-api-v3-e2465afe` as `ddp-openstates-api:local` and recreate `api` only; re-check `healthz`; report; do not rebuild at another commit.
Then stop; I post `reply-verified-sc-api-v3` (Mac side: the same three bills on the Mac api-v3 after the PM or Ramon refreshes it; the Mac copy is not yours).

## Part 2 (ddp-sync; its own go; CONDITIONAL): the loader's core to `d8719e90`
Only if the "do not recreate ddp-sync until the permissions proof" hold from your heads-up `14cbacd` (SYNC-255) is lifted, and only under a go that names ddp-sync and the pin. The reason it matters: the core pin's drift check wants image, api-v3 and ddp-sync on one commit (Ramon's "one combined core pin"), and ddp-sync's own core decides how its pipeline reads versions. If it is still held, **skip Part 2, say so, and report the Part 1 drift lines**; nothing in Part 3 needs it. When it runs: `DDP_CORE_SHA=d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` and `DDP_SCRAPERS_SHA=3e1b6a20d64de5a8abc24fb22741b4ec390c0016` (the scrapers commit the v168 image carries per the PM; ddp-sync is built at the image's scrapers commit, SYNC-188), rollback tag `ddp-sync:pre-core-d8719e90`, **in-flight check right before the swap (a ddp-sync recreate resumes Fargate runs in flight as "orphaned": the California runs, Vermont, any state; do not recreate while one is going)**, no ddp-sync job in the last 10 to 12 minutes, `pipeline_locks_cleared_at_startup`, then the gate exits **0** with image, api-v3 and ddp-sync all `d8719e90`.

## Part 3a (read-only dry run, once, no `--commit`; run after Part 0, it needs no go)
**Code:** core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` from a throwaway copy on `PYTHONPATH` (the proofs of 0c; print `openstates.__file__`), not `ddp/main`, not the live core (`fcb67055` has no #268: it would report 0 stale).
`os-text-extract refresh-extraction sc --session <the identifier read in 0f> --dry-run`
**Expected exactly (my dry run on the Mac replica today, core `d8719e90` exported with `git archive`, archived bytes read from the Mac's local archive):**
```
sc: [DRY RUN] bills_with_stale_docs=275 stale_docs=275 diffs_would_change=275 docs_skipped=0 docs_refused=0
```
Production's archive is read local-first then from the object store; the command never fetches from the legislature's site (the code says so). Paste the line as printed, the start and end time, and where the bytes came from if it prints that. **Stop and report (do not commit) if:** `stale_docs` is outside 270 to 280; `bills_with_stale_docs` is not equal to `stale_docs`; `docs_refused` is not 0; `docs_skipped` is more than 0 (a skip means bytes it could not read: print the first reasons in full); any traceback; the output names another state; or Part 0c is not as above. A run time over 20 minutes is worth a note, not a stop.

## Part 3b (the write; HOLDS for a go note naming this file, South Carolina and the count; only after Part 1 is read back as verified)
Gates: restore point recorded (UTC) just before; nothing in flight (no South Carolina scrape, import, archive, LegBot; no other recompute, load, rebuild or restart); no ddp-sync job in the last 10 to 12 minutes; **not within 90 minutes before Sunday 02:00 UTC or the nightly starts, and South Carolina's own run (read its next start) must not be running or about to start**; a repeat dry run just before the save prints the same line as 3a (any change: stop).
1. **Backup first (as for Delaware's 12-09 refresh-extraction commit):** save all South Carolina 2025-2026 document rows for the **275 bills** with an empty "Filed" page (id, bill id, note, date, source url, media type, raw text, error flag, hash, archive location, OCR fields, comparison text, version flag, baseline id) to a mode-600 file on the host; report the row count (**expected 1,790 documents in those 275 bills**, the Mac count) and its md5.
2. **Commit, once, all-or-nothing, never retried with another number:** `os-text-extract refresh-extraction sc --session <identifier> --commit` (same core copy). **Expected:** `sc: [COMMITTED] bills_with_stale_docs=275 stale_docs=275 diffs_corrected=275 docs_skipped=0 docs_refused=0` (the committed line says `diffs_corrected`; Delaware printed `diffs_corrected=0` where the trial said `diffs_would_change=0`).
3. **Trial after (a dry run, read-only):** `sc: [DRY RUN] bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 ...`.
4. **After, read-back SQL (read-only):** the first two queries of 0f: **Filed 4,044 documents, 0 is_error, 0 empty, comparisons 3,735 (the Filed page's comparison for each re-read bill may now exist: report the number; I expect it to rise, up to 3,735 + 275 = 4,010, only where the bill has an earlier version to compare with)**; all documents 10,512, 0 error, 0 empty; the fingerprint query: **8,722 documents | 3,769 bills | the same md5 as before the commit** (any difference: stop and report, the backup is the way back, and rollback is Ramon's call); against the backup: **exactly the 275 "Filed" rows differ in text, nothing else changed in them except their comparison and flag; no other bill's rows differ**; the 10 veto-override bills now have text (lengths: the Mac's shortest of the 275 is 421 characters; **none under 200**).
5. Report: lines as printed, times (UTC), the backup's count and md5, the restore point. No restart, no scrape, no LegBot.
6. **Rollback, only if Ramon asks:** restore the 275 bills' document rows from the step 1 backup (a data restore from your own backup is Ramon's call, not automatic); the RDS restore point is the last resort.

## Not authorized
Any other state or `all`; a `--session` other than South Carolina's stored 2025-2026; `reextract`, `relabel`, `relabel-non-bills` or `recompute-diff-order` for any state; a South Carolina scrape, re-import, people load or archive run; any manifest rollout (ddp-open-states #687 or any), session rows, `replica_routing`, `legbot_replica`, scorecard steps, LegBot, Voatz, timing entries, switch-on, `status: live`; building or registering a scrapers image (Ramon's command); the Mac api-v3 copy (the PM or Ramon runs it); a rebuild or restart of anything but what each Part names; a core other than `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` (never "main" or "latest"); any value or secret in a reply; any S3 or AWS read that is not the command's own archive read.

## What I check on the Mac side afterwards (read-only; mine)
* **After Part 1:** the Mac api-v3 refreshed to `e2465afe`, then the same three bills and the one-bill-per-state comparison; the move `ea56e3b3` to `e2465afe` is a real fast-forward of one pull request; the build's core and the gate lines as you print them.
* **After Part 3b (once the replica has caught up):** 0 empty "Filed" documents in South Carolina; the fingerprint query equals the Mac's 3,769 bills byte-identical; `quality_check.py --structural sc` with core exported from the full pin (`git archive d8719e90... openstates`), expecting the 12-08/09 result (4 of 5 pass, 0 failures) unchanged; `quality_check.py --coverage sc 2025-2026` (dummy key): Tier 1 4,046 = 4,046; ten enacted bills' "Filed" against the last dated printing read by eye (OPEN-1497 acceptance 4); `validate_bill_stages sc` unchanged (`passed_both_without_passed_one` 9). I post `reply-verified-sc-reextract` and the result on OPEN-976, OPEN-1497 and OPEN-1498.
* **Not yours, not asked here:** the dev LegBot rerun of the 8 enacted bills (H 4709, H 5538, H 4187, S 275, S 336, S 996, S 1162, S 769; expect `bills_skipped_empty=0`, and a real `bill_changelog` for bills with two or more versions). It is the PM's run under Ramon's word, after Parts 1 and 3b.
* **What I cannot check:** RDS-side lag and the host's logs; I rely on your pasted lines.

## Not verified
Production's numbers (everything above is the Mac replica's); that production's archived bytes equal the Mac's local copies (the dry run's `docs_skipped` and `stale_docs` answer it); that the image's core is `d8719e90` (the PM's statement); whether South Carolina has a timing entry; the host api-v3 checkout's state.

## PROPOSED pop-up wording for Ramon (PROPOSED, NOT a go)
Part 1: "South Carolina: update the production data service (api-v3) so every dated version of a South Carolina bill carries its stage, text and 'what changed' comparison. Only api-v3 restarts (about 10 seconds down), no data changes, and the old version goes back if a check fails. Go?" Part 3b: "South Carolina: 275 enacted bills have an empty 'Filed' page. This re-reads the saved copy of those pages (not the legislature's site) and fixes them, and recomputes those bills' 'what changed' text. It changes only those 275 bills' text and comparisons; the other 3,769 are checked to be identical; a backup is taken first. Dry run showed exactly 275. Run it for real?"

Tickets: OPEN-976, OPEN-1497 (core #268), OPEN-1498 (api-v3 #88); epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
