# REQUEST (NOT A GO): Iowa, the OPEN-913 text refresh and the OPEN-962 recompute: read first, dry runs, and a commit only if a dry run shows something left to save. 2026-12-04 (Mac side, Onboard New States; OPEN-673, OPEN-962, OPEN-913, OPEN-146)

This is a request, not a go. The Project Manager session writes the go note and quotes Ramon. Nothing in Parts 1 to 4 is run until a go in your session names this file. Part 0 is read-only and can be answered now.

## What I need from you (in this order)
1. **Part 0, read-only, now:** confirm what your own 11-28 result says is already saved for Iowa, with the production numbers below. Paste the exact lines.
2. **Part 1, only under a go naming this note: `os-text-extract refresh-extraction ia` DRY RUN** (the text refresh, OPEN-913). Report the exact lines. Do not commit.
3. **Part 2, same go: `os-text-extract recompute-diff-order ia --dry-run`** (the recompute, OPEN-962), **only after Part 1 has been reported** (order: refresh first, recompute second; see "Why this order"). Report the exact lines. Do not commit.
4. **Part 3 and Part 4 (the two commits): HOLD until a go note that names them.** I expect them to be unnecessary (see the next section). If a dry run shows work left, I say so in a short `update-` note and the PM writes a go for exactly the part that has work.

## The thing you and the PM must know first: both were already saved on 11-28
Ramon's 12-04 answer in the PM's /ask-me was **"Yes, both (Recommended)"** on "the OPEN-962 recompute commit and the OPEN-913 text refresh". The Iowa ticket (OPEN-673) was written as if both commits were still held. **Your own notes say they were saved:**
* `record-ramons-gos-from-the-go-walkthrough-20261128` (19:30 UTC): Ramon's go for "**Iowa both parts** (`refresh-extraction ia` 397 documents, then `recompute-diff-order ia`, saved only if the repeated trial still shows 1,003 version changes and nothing outside Iowa)".
* `result-saves-iowa-wyoming-north-dakota-done-oklahoma-running-20261128` (20:26 UTC): refresh pre-trial `bills_with_stale_docs=347 stale_docs=397 diffs_would_change=1484 docs_skipped=0 docs_refused=0`, **committed `diffs_corrected=1484`**, trial after `stale_docs=0 diffs_would_change=0` (19:47 to 20:11 UTC); then the recompute trial after the refresh `4284 bills checked | unchanged=6003 corrected=181 nulled=447`, `is_bill_version changed=1003`, **saved `[COMMITTED]`**, trial after `corrected=0 nulled=0`, `not_a_version=1003`.
* **The Mac replica agrees (read-only, 12-04, db `openstates_rds_repl_20260911`, port 5433):** Iowa has **6,631 saved documents: `is_bill_version` true 5,628, false 1,003, null 0** (the 1,003 matches your save); **1,484 documents were last written between 19:40 and 20:30 UTC on 11-28** (your 1,484); **no Iowa document written after 11-28 20:30 UTC** (newest `updated_at` 11-28 20:03:41 UTC), so the **Sunday 11-29 full Iowa run (`ia-749d2dba9c56`) did not undo either save**; non-empty comparisons on real versions 1,239 (none on a non-version); 34 empty-text documents (the image-only scans) and 11 non-error documents under 100 characters (all `Amendment` papers, none a version); the papers the refresh targets read in full: HF 2754 "Signed Enrolled Bill (PDF)" 116,149 characters, SJR 9 "Enrolled" 1,761 and SJR 11 "Enrolled" 2,892 (your 11-27 expectation of 1,761 and 2,892: exact).
* So, on the evidence I can read, **the work Ramon said yes to is done.** Ramon's yes does not need to be spent again: this note asks you to **prove it on production with dry runs that should read zero**. If production reads zero, the answer is "already saved, nothing to commit", and the PM should not write a go for a commit.
* **What I cannot see:** production itself (the replica only follows RDS; I believe it is the same data, you can tell me otherwise), and whether anything after 11-28 re-wrote Iowa text on RDS other than the importer (Part 0 settles it).

## What must be live first (read from the newest prod notes; "merged" is not "live")
* **Nothing new has to be released for these steps.** The code is the core that you already ran on 11-28 and that is live now:
  * Refresh needs core with OPEN-913 (#183, merge `c5a44e72`) and OPEN-930 (#186, merge `debe29ac`); recompute needs OPEN-962 (#197, merge `1ffc3f54`, the v102 core). **All four are ancestors of core `7351900dd06475028ef25d2613f3c8173a100fe2`** (checked with git in the core repo today; `7351900d` is committed 12-03 16:07 EST), **the core your ddp-sync checkpoint `098e8dd` (12-04 07:14 UTC, clean) says is baked into the running ddp-sync image (pins core `7351900d`, scrapers `a67a8b17`)**. Between `1ffc3f54` and `7351900d` no commit touches Iowa's file or `version_ordering.py`/`text_extract.py` for Iowa (the changes are South Dakota's `218A` rule #231, Utah, Oklahoma, the word-view switch that no state sets): so the dry runs should read exactly as your 11-28 trials left Iowa.
  * **How to run:** as for every one-off pass (RUNBOOK "prod agent's one-off passes"): `os-text-extract` from a **throwaway worktree of core `7351900d` on `PYTHONPATH`**, never the production checkout; say in your report which core commit it printed/ran. If the worktree is older than `1ffc3f54`, stop.
* **No core pin cycle (OPEN-1215), no scrapers image (v133 is a separate request), no manifest rollout, no ddp-sync restart is needed or wanted for this.** Do not wait for them and do not start them for Iowa.
* **Iowa's data on RDS must be the data you saved:** Part 0 checks it (one run since: the 11-29 weekly run, no archive after it until your 18:42 re-run).

## Baselines and expected numbers
Left column: what you recorded on 11-28 (your numbers). Right column: what I expect now. **Re-measured by me today on the Mac replica:** the Part 0 counts above. **Not re-measured (not possible without running the tool):** the two dry-run lines; those are yours to run.

| Part | Command | 11-28 before the save | Expected now (already saved) |
|---|---|---|---|
| 1 | `refresh-extraction ia` (dry run) | `bills_with_stale_docs=347 stale_docs=397 diffs_would_change=1484 docs_skipped=0 docs_refused=0` | **`stale_docs=0 diffs_would_change=0`**, `docs_refused=0`. A few image-only scans may show as errors or unchanged: report exactly what the lines say (34 empty documents on the replica) |
| 2 | `recompute-diff-order ia --dry-run` | after the refresh: `4284 bills checked \| unchanged=6003 corrected=181 nulled=447`, `is_bill_version changed=1003` | **`corrected=0 nulled=0`, `is_bill_version changed=0`, `not_a_version=1003`** (and `diff_baseline_id` no change); no non-Iowa change |

**If a line is not what is in the right column: stop before any commit and tell me the exact lines.** Do not commit a different count than the one you read. The 11-28 totals, if a dry run ever reads them again, are: refresh 397 documents / 1,484 comparisons; recompute (after the refresh) 181 corrected plus 447 emptied, 1,003 version flags, about 1,004 non-empty comparisons on real versions after the whole job (the replica now reads 1,239 non-empty on 5,628 versions: it counts all kinds; I did not re-derive 1,004).

## Part 0. Read-only, now (production database)
```sql
SELECT count(*) AS docs,
  count(*) FILTER (WHERE d.is_bill_version) AS versions,
  count(*) FILTER (WHERE d.is_bill_version IS FALSE) AS not_versions,
  count(*) FILTER (WHERE d.is_bill_version IS NULL) AS unflagged,
  count(*) FILTER (WHERE COALESCE(d.diff_from_previous_version,'')<>'' AND d.is_bill_version) AS nonempty_diffs_on_versions,
  count(*) FILTER (WHERE COALESCE(d.diff_from_previous_version,'')<>'' AND NOT d.is_bill_version) AS nonempty_diffs_on_non_versions,
  max(d.updated_at) AS newest_write
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id=d.bill_id
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%';

SELECT b.identifier, d.version_note, length(d.raw_text) AS chars, d.is_bill_version
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id=d.bill_id
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ia/%'
  AND ((b.identifier='HF 2754' AND d.version_note LIKE 'Signed Enrolled%')
    OR (b.identifier IN ('SJR 9','SJR 11') AND d.version_note='Enrolled'))
ORDER BY 1;
```
**Replica read (12-04) to compare with:** docs 6,631; versions 5,628; not_versions 1,003; unflagged 0; non-empty comparisons on versions 1,239, on non-versions 0; newest write 2026-11-28 20:03:41 UTC (a production read that shows a **later** write on Iowa documents, or a different 1,003, means something else wrote and Part 1 and 2 matter). Second query: HF 2754 116,149; SJR 9 1,761; SJR 11 2,892 (all true).
Also say: (a) whether any run you did after 11-28 20:30 UTC wrote Iowa document text or flags other than the importer (the 11-29 weekly run `ia-749d2dba9c56` and your 18:42 archive re-run); (b) the core commit the host's `os-text-extract` would run for these steps.

## Gates BEFORE Parts 1 and 2 (both are read-only dry runs, but they run for tens of minutes on RDS; say which fail)
* **Not Sunday 02:00 UTC:** Iowa's weekly run is the **next scheduled Iowa start, Sunday 12-06 02:00 UTC** (default weekly slot; Iowa has no timing entry; source: your 12-03 20:00 read reply, cited by the Iowa ticket). **Finish Parts 1 and 2 before 12-06 01:30 UTC, or wait until the Iowa run and its archive are done.** Also keep clear of any nightly start (WA 02:30, USA 03:00, PA 04:00 in the 12-02 note; confirm in ddp-sync `main`, I did not re-read them).
* Nothing in flight for Iowa (a state has one run at a time; a manual trigger answers 409); no ddp-sync job in the last 10 to 12 minutes; no ddp-sync restart; no other heavy load or archive running on the host that you would not start on top of another.
* The code is what I say: the throwaway worktree is core `7351900d...` (print the SHA).
* Rollback point: record **now** (UTC) as the restore point (you cannot read RDS's latest restorable time); the refresh has **no undo file**, its only way back is the database restore (your 11-28 note); the recompute writes a change list you keep. (Dry runs write nothing; this matters only for Parts 3 and 4.)

## Why this order (refresh first, recompute second)
`refresh-extraction` rewrites the text and itself redoes each touched bill's comparisons (1,484 on 11-28); `recompute-diff-order` then works from the stored text. Your 11-28 trial showed it: the recompute after the refresh had 628 left (181 + 447), not the 1,608 predicted before it. Running the recompute first would diff the old text, and the refresh would redo it. So dry runs go in the same order; if a commit is ever needed, refresh commit, then a **fresh recompute trial on the live result**, then the recompute commit only if it still reads the agreed counts (as on 11-28).

## Parts 3 and 4 (the commits): HOLD, written out so a go note can name them
Only if the matching dry run is **not** zero, and only on a go note that names the part and the count:
* **Part 3: `refresh-extraction ia --commit`.** Gate: the dry-run count is the count the go note names; `docs_refused=0`; no document shortens. After it: trial must read `stale_docs=0 diffs_would_change=0`.
* **Part 4: `recompute-diff-order ia --commit`.** Gate: a repeated dry run still shows the count the go note names and `is_bill_version changed` equal to the count the go note names (**1,003 was the 11-28 figure; today it should be 0**), nothing outside Iowa. After it: trial must read `corrected=0 nulled=0`. Keep the change list.

## Not authorized
Any commit (Parts 3 and 4) without a go note that names it and its count; any other state, `all`; any scrape, re-import, archive or LegBot run; the two stale Iowa vote rows (HF 593 House 89-0 of 2025-05-12, HF 2480 H-8468: no delete, per the 12-02 go); `--wordwise`; any manifest rollout, core pin change, image build or ddp-sync restart or rebuild; `replica_routing`, `legbot_replica`, `status: live`, any scorecard or Voatz change; Iowa's wave-6 switch-on (a separate decision, not asked yet).

## What I check on the Mac side after (I post `reply-verified`; stop until I do)
After your report of Part 0 (and Parts 1 and 2): Iowa's counts on the replica against your lines (6,631 / 5,628 / 1,003; the three signed papers' lengths; no unrelated Iowa text change); Stage 3 gates (`quality_check.py --structural ia`, the version-stage line); then **the Iowa dev LegBot sample (OPEN-588 lead), which the ticket says waits for exactly these two steps** (text final), and the eligibility re-measure (OPEN-951) using the replica after the next replication. I post `reply-verified` on ops-handoff when done. **After your report you stop (no commit, no other step) until a note from me or a go from Ramon.**

## What I did not verify
Production's Iowa state (only the Mac replica); that the host's `os-text-extract` runs a core at or after `1ffc3f54` (the worktree makes it irrelevant; I did not read the host); the nightly start times (from my 12-02 note); that the 1,239 non-empty comparisons equal the "about 1,004" of the 11-27 estimate (different counting; I did not re-derive); the 11-28 refresh's "397 documents" against the replica's 1,484 comparison writes (the two are different units: documents with new text vs. documents whose comparison was redone).

Tickets: OPEN-962, OPEN-913, OPEN-930, OPEN-673, OPEN-588, OPEN-951; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
