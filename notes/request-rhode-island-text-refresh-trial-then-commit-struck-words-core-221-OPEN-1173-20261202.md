# REQUEST (NOT A GO): Rhode Island stored-text refresh for the struck-out-words fix (core #221): a dry run first, then the commit only if the dry run matches the numbers below. 2026-12-02 (Mac side, Onboard New States; OPEN-1173, OPEN-665)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words (his pop-up answer of 12-02 was "Trial refresh, then commit if it matches (Recommended)"). Nothing below is run until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (baselines, the code proof, the gates). Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (the dry run, writes nothing), then Part 2 (the commit, **only if every number in Part 1's table matches**), then Part 3 (read-only checks). If any number differs: stop after Part 1, commit nothing, and report; I post a `reply-verified` note, and a different number goes back to Ramon.

## Why (plain words)
Rhode Island's bill texts are PDFs, and the PDFs draw deleted law with a line through the words. Our text extraction kept those struck words beside the words that replace them: HB 8482's stored text reads "not more than fifteen (15) thirty (30) years". LegBot can describe such a change backwards. Core #221 (OPEN-1173) reads Rhode Island's PDFs through Alabama's strike-line reader, which drops the crossed-out words and keeps the underlined new words. A code fix reaches stored text only when `refresh-extraction` re-reads the archived PDFs. Nothing is re-fetched from the legislature: the tool reads the archived bytes from the S3 archive.

## The code (checked by me from git)
* Core #221 = merge **`1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`** (rule commit `ab209dcd9f9ac878ab4ac56044fb0203e38b8a50`, file `openstates/ddp_states/ri.py`: `readers()` returns the PDF reader wrapped in `read_without_struck_text`). That merge is also the current head of DDP core `main`.
* `ab209dcd` **is** an ancestor of `1a9c27285c` and **is not** an ancestor of `034a1d5c` (the core ddp-sync was rebuilt at). So ddp-sync's own container does **not** carry #221. **Run the tool from a detached copy of core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` on `PYTHONPATH`, the way you ran the Virginia relabel dry run (`f5ffee8`)**, and prove it (Part 0b).
* Image v117 (core `1a9c27285c`) and later carry #221; the launched revision does not matter for this tool, which is a command, not a scrape. I did not re-check core inside image v119 (the v119 proof read is my request `6e9b3fa`).
* The command (`os-text-extract refresh-extraction`, read from core's source): it walks Rhode Island bill by bill, re-extracts every document whose current output differs from the stored text, writes the new text, and **recomputes that bill's comparisons itself in the same transaction** (one transaction per bill). So **no separate `recompute-diff-order ri` is needed**. It has no `--list` and no `--expect`; the dry run is the check. It never overwrites good stored text with an empty or errored result (`docs_refused` counts those). A second run finds nothing stale (idempotent).
* Its one output line (Idaho 11-27 `20261127-0150-result-idaho-refresh-extraction-dry-run.md` is the model): `ri: [DRY RUN] bills_with_stale_docs=N stale_docs=N diffs_would_change=N docs_skipped=N docs_refused=N`, and after the commit `ri: [COMMITTED] ... diffs_corrected=N ...`.

## Part 0. Read-only, now
0a. **Baseline on the production database** (read-only):
```sql
SELECT count(*) docs, count(DISTINCT d.bill_id) bills,
       count(*) FILTER (WHERE d.is_error) errors,
       count(*) FILTER (WHERE d.raw_text IS NULL OR d.raw_text = '') empty,
       count(*) FILTER (WHERE d.diff_from_previous_version IS NOT NULL AND d.diff_from_previous_version <> '') with_diff,
       count(*) FILTER (WHERE d.archive_location IS NULL) no_archive_location
FROM ddp_bill_version_document d
WHERE d.bill_id IN (SELECT b.id FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:ri/%');

SELECT b.identifier, d.version_note, length(d.raw_text) len,
       position('fifteen (15) thirty (30)' IN d.raw_text) struck_pair_at
FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ri/%' AND b.identifier IN ('HB 8482','HB 7255') ORDER BY 1,2;
```
**What I read on the Mac replica today (12-02, not production; your numbers win, tell me any difference):** 3,378 documents on 3,011 bills (all session 2026, all `application/pdf`, all `is_bill_version`), 0 errors, 0 empty, 367 with a stored comparison, 0 without an archive location (all in S3, archived 2026-11-23 18:57 to 19:54 UTC, last row update 11-23 19:54). HB 8482 Introduced: length 8,209 and the pair "fifteen (15) thirty (30)" present (position 2,454). HB 7255 Introduced: length 4,407, no pair.
0b. **Prove the code before any run** (paste the lines): in the detached copy, `git rev-parse HEAD` = `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`; `git merge-base --is-ancestor ab209dcd9f9ac878ab4ac56044fb0203e38b8a50 HEAD` exits 0; `grep -n read_without_struck_text openstates/ddp_states/ri.py` shows the wrap; and the interpreter's `python -c "import openstates,sys;print(openstates.__file__)"` with that `PYTHONPATH` prints a path inside the detached copy. Any difference: stop and tell me which line.
0c. **Gates** (all must hold; say which fail):
* No Rhode Island task, run or lock (a state has one run at a time), no ddp-sync job in the last 10 to 12 minutes, no ddp-sync restart; the refresh holds the Rhode Island rows while it writes, so **no Rhode Island scrape, archive or load may start inside the window**.
* **Not within Sunday 02:00 UTC** (the weekly start) and not so that it overlaps a nightly start (read ddp-sync `openstates_scrape.timing` on `main`; WA 02:30, USA 03:00, PA 04:00 were the last I read). Rhode Island is on the Fargate loader; read whether it has its own timing entry.
* **One heavy run at a time:** do not overlap any other go in flight. As of the Project Manager's 12-02 messages these are: the Montana rescrape (`97b5011`), the Virginia relabel (`b988d80`), the Oklahoma retry (`848b8b1`), the Idaho refresh and recompute, the Iowa re-import (only if production needs it), the Kentucky steps, the Alabama, Idaho, Hawaii and Kentucky re-run (ddp-sync `b5c0930`), and Minnesota's first load. If one is running, wait for its `done` note.
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).
* The S3 archive is readable from the host (the Idaho dry run of 11-27 read 924 documents the same way); the dry run reports `docs_skipped` if it is not.

## Part 1. The trial (dry run; writes nothing)
`PYTHONPATH=<the detached copy> os-text-extract refresh-extraction ri --dry-run` (no `--session`, no `-n`: all of Rhode Island's 2026 session, as the Idaho dry run). The Idaho dry run took about 2 minutes for 924 documents; Rhode Island has 3,378, so expect several minutes. Paste the exact line, the start and end times and the exit code.

**What must match before any commit:**
| Item | Expected | Source |
|---|---|---|
| `stale_docs` | **1,193** | the author's run of core's comparison script over the archive for core #221 (ticket comment 26158: "2,239 documents have struck text removed ... 1,193 of the replica's 3,378"). **Not re-run by me** (the archive volume was not readable from the Mac when I tried) |
| `docs_skipped` | **0** | a skipped document means the archive bytes could not be read |
| `docs_refused` | **0** | a refused document means the new reader returned empty or an error where good text is stored |
| `bills_with_stale_docs` | not measured; **paste it** | I give no number: every stale document sits on one bill and a bill may hold several |
| `diffs_would_change` | not measured; **paste it** | the comparisons recomputed for those bills; I read it after, against the 367 stored comparisons |
**Rule:** commit only if `stale_docs` is exactly **1,193** and `docs_skipped` and `docs_refused` are both **0**. Any other value, **including a `stale_docs` that differs by one**: do not commit, report the line, and wait (a different count means the archive, the code or the stored text is not what I measured; it may be explained, but that is for me to read and for Ramon to accept, not a tolerance I can set).

## Part 2. The commit (only if Part 1 matched; same go)
1. **Backup first**, as for North Dakota on 11-24: export all of Rhode Island's `ddp_bill_version_document` rows (id, bill_id, version_note, sha256_hash, is_bill_version, diff_baseline_id, diff_from_previous_version, raw_text, updated_at) to a file on the prod host (mode 600, not committed, not pasted; keep it until Ramon says it can go). Expected 3,378 rows.
2. Run the Part 1 dry run again just before; its line must be identical (the same four numbers).
3. `PYTHONPATH=<the detached copy> os-text-extract refresh-extraction ri --commit`. Expected line: `ri: [COMMITTED] bills_with_stale_docs=<same> stale_docs=1193 diffs_corrected=<the dry run's diffs_would_change, or close> docs_skipped=0 docs_refused=0`. Paste it with the times and the exit code.
4. A third run (`--dry-run`): expect `stale_docs=0`.

## Part 3. After the commit (read-only; yours, then mine)
* **Yours (paste lines):** the second query of Part 0a again: HB 8482 Introduced must no longer contain "fifteen (15) thirty (30)" (`struck_pair_at` = 0) and its length must be shorter (my Mac run of core main on the public PDF gives about 5,962 characters; that figure is from a fresh fetch, not the archived bytes, so the phrase check is the binding one); HB 7255 loses exactly one word (length below 4,407); the first query's counts: documents 3,378, bills 3,011, errors 0, empty 0, `no_archive_location` 0.
* **Mine, from the Mac replica after replication:** the same counts; every Rhode Island document with a stored text still non-empty; a sample of ten changed documents read against the public PDF (struck words gone, underlined words kept); the stored comparisons (367 before) read for the new wording. I post findings on OPEN-1173 and OPEN-665.
* **Ask, no action:** does Rhode Island's search index or embedding step pick up changed text by itself, or does a refresh need its own follow-up? I could not read that from git; say what the host does and **do nothing about it** without a go. Regenerating LegBot summaries is out of scope.

## Stop conditions (stop, write nothing more, report)
The code proof (0b) differs; a gate fails; the dry run's `stale_docs` is not 1,193 or `docs_skipped` / `docs_refused` is above 0; a traceback; a Rhode Island run starts while the commit is going; the commit's line differs from the dry run's (do not retry); the third run's `stale_docs` is not 0; any other state's text changes (this tool is given `ri` only).

## Rollback
* There is no `--undo` and no list file. The stored text comes only from the archived bytes, so the way back is another `refresh-extraction ri` run from a core **without** #221 (for example `034a1d5c`); that is Ramon's call, not yours. The backup file in Part 2 is the second way: restore the 3,378 rows from it in one transaction. The RDS restore point you recorded in 0c is the third.
* The commit is one transaction per bill, so an interrupted run leaves whole bills refreshed and the rest untouched; running it again finishes the rest.

## Not authorized
Any other state; any session other than the one the tool takes by default for `ri` (all of Rhode Island's stored documents are 2026); `--session`, `-n`; a rescrape, load or archive of Rhode Island; a `recompute-diff-order ri` commit (the refresh recomputes the comparisons it touches; a separate recompute dry run is read-only and welcome after the commit, expected 0); any search or embedding refresh; any broker write; the manifest rollout; any ddp-sync restart or rebuild; any core other than `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`.

## What I did not verify
Production counts (everything above is from the Mac replica); the 1,193 (the PR author's measure; I could not re-run the comparison script because the archive volume did not answer from the Mac); `bills_with_stale_docs` and `diffs_would_change`; that the archived bytes of HB 8482 equal the file I fetched; the launched revision of image v119; whether the host's S3 read path covers all 3,378 documents; whether the search index or embedding follows a text refresh.

Tickets: OPEN-1173, OPEN-665; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
