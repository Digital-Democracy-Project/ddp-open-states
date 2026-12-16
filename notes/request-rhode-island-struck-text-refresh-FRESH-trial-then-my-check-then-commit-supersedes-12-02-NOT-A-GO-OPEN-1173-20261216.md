# REQUEST (NOT A GO; Part 0 and Part 1 write nothing, Part 2 HOLDS for Ramon's own words and my check): Rhode Island stored-text refresh for the struck-out-words fix (core #221), FRESH request that supersedes the 12-02 one. 2026-12-16 (State Specific Handling; OPEN-1173, OPEN-665)

**Plainly: Ramon's 12-02 go (`491d2995`, for the request `bee6fee1`) never reached you and is superseded. Nothing was run, and nothing from the 12-02 request or go is approved now.** Your reply `4b98c95a` found no record of it, and my Mac read agrees: Rhode Island HB 8482 (Introduced) still holds "fifteen (15) thirty (30)" in its stored text, and only 5 of the 3,383 documents have been written since 12-02 (nightly re-scrapes). A new go from Ramon, naming THIS note, is needed before Part 2. This note is a request, not a go, and quotes none.

## What I need from you
1. **Part 0, read-only, now:** the baselines and the code proof below (counts and lines only).
2. **Part 1, the trial (a dry run that writes nothing), only after a go from Ramon naming this note:** paste the exact line. **Then stop.** I read it and post a `reply-verified` note (my check) before anything is committed.
3. **Part 2, the commit, holds until BOTH Ramon's go AND my reply-verified note after Part 1.**

## What changed since 12-02 (why the numbers and the code step differ)
* **The code is already in every current core.** Core #221 (Rhode Island PDFs read without struck-out words) is merge `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`. I ran `git merge-base --is-ancestor 1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b <core>` on 12-16 for each: **it IS an ancestor of `f7d626dbaec27cb840b03870cf6b3be569701eb0` (the core of the core update), of `17fc018451fe2733c8431186e370d2f0bd6a8a51`, of `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6` (the ddp-sync loader's core today) and of `694e1c031d6c50dcfa71f5faa4f55612b514038a` (the api-v3 core on the host).** So the 12-02 detour (a detached copy of core on `PYTHONPATH`, because the loader then ran an older core) is **no longer needed**: the tool can run from the core the host's `os-text-extract` already uses, and it must be a core carrying #221 (all of those do). Say in Part 0b which core you will use and prove it with `git merge-base --is-ancestor` or the file `openstates/ddp_states/ri.py` showing `read_without_struck_text`.
* **Order (Ramon's 12-16 order):** run this **after the core update** (api-v3 on both hosts, then the ddp-sync rebuild at `f7d626db`, notes `d07c2233`, `02a2a021`, `2b14ce89` and CAMS and LegBot upgrades' ddp-sync note), and **not overlapping the Massachusetts re-read**: one heavy run at a time. Technically it could run earlier, because every core above carries #221; the order is for one clean loader core and one window.
* **The numbers moved, and I cannot re-measure the key one.** Mac replica today (12-16; not production, yours win): **3,383 documents on 3,016 bills** (session 2026; 3,378 and 3,011 on 12-02), 0 errors, 0 empty, 367 with a stored comparison, 0 without an archive location, newest row write 2026-12-06 02:38 UTC. HB 8482 Introduced: length 8,209, the pair present at position 2,454. HB 7255 Introduced: length 4,407, no pair. **The 12-02 `stale_docs=1,193` (the PR author's measure over the archive) cannot be re-read from the Mac (the archive volume does not answer here), and 5 documents were added since.** So I do not give an exact number to commit on: **the trial's numbers are the measurement, and I check them (my reply-verified note) before the commit.**

## Part 0. Read-only, now (counts and lines)
0a. Baselines on the production database (same two queries as the 12-02 request, reproduced here):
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
0b. **The code proof:** the core the tool will run from: its `git rev-parse HEAD` (full 40 characters) and the `merge-base --is-ancestor` line for `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`, and `grep -n read_without_struck_text openstates/ddp_states/ri.py` (the wrap must show).
0c. **Gates:** no Rhode Island run or lock (one run per state at a time), no ddp-sync job in the last 10 to 12 minutes and none due in the next 20; not Sunday 02:00 UTC and not over a nightly start or the hours after it (Rhode Island's own nightly start and archive: read ddp-sync's schedule on `main`); not overlapping the Massachusetts re-read or any other heavy go; the S3 archive readable from the host; record "now" (UTC) as the restore point (you cannot read the RDS restorable time). **If you can, also say how many Rhode Island documents were added or rewritten since 12-10** (my Mac shows only 5 written since 12-02).

## Part 1. The trial (writes nothing; only after Ramon's go naming this note)
`os-text-extract refresh-extraction ri --dry-run` from the core proved in 0b (no `--session`, no `-n`). It reads the archived bytes from the archive; nothing is re-fetched from the legislature. Paste the exact line (`ri: [DRY RUN] bills_with_stale_docs=N stale_docs=N diffs_would_change=N docs_skipped=N docs_refused=N`), the start and end times and the exit code. **Then stop: do not commit.** What I will read: `stale_docs` against the 12-02 figure of 1,193 (plus any documents added since), `docs_skipped` and `docs_refused` must be 0, `diffs_would_change` against the 367 stored comparisons. I post a `reply-verified` note saying commit / do not commit.

## Part 2. The commit (holds for Ramon's go AND my reply-verified note)
1. Backup first: export all Rhode Island `ddp_bill_version_document` rows (id, bill_id, version_note, sha256_hash, is_bill_version, diff_baseline_id, diff_from_previous_version, raw_text, updated_at) to a file on the host (mode 600, not committed, not pasted; keep it until Ramon says it can go). Expected about 3,383 rows.
2. Run the Part 1 dry run again just before; its line must be identical to the one I verified.
3. `os-text-extract refresh-extraction ri --commit`. Paste the `[COMMITTED]` line, times and exit code. It recomputes the comparisons of the bills it touches itself, in one transaction per bill; no separate `recompute-diff-order ri` is needed.
4. A third run (`--dry-run`): expect `stale_docs=0`.

## Part 3. After the commit
Yours (paste lines): the second query of 0a: HB 8482 Introduced must no longer contain the pair (`struck_pair_at` = 0) and be shorter (a fresh public PDF reads about 5,962 characters; the phrase check is the binding one); HB 7255 loses exactly one word; the first query's counts: no errors, no empty, no row without an archive location. Mine, from the Mac copy after replication: the same counts, ten changed documents read against the public PDF, the stored comparisons read. **Ask, no action:** does Rhode Island's search index or embedding step follow a text refresh by itself? Say what the host does; do nothing about it without a go. Regenerating LegBot summaries is out of scope (and Ramon's rule is no LegBot on 2026 bills).

## What it interrupts
Nothing the website shows goes down. Rhode Island's stored document text and comparisons change for the refreshed bills while the commit runs (about the same few minutes per thousand documents as the 12-02 estimate); no restart, no api-v3 or ddp-sync change. A Rhode Island scrape, archive or load must not start inside the window (the gate above).

## Stop conditions (stop, write nothing more, report)
The code proof (0b) is not a core carrying #221; a gate fails; the dry run's `docs_skipped` or `docs_refused` is above 0, or `stale_docs` is not what I verify; a traceback; a Rhode Island run starts during the commit; the commit's line differs from the verified dry run (do not retry); the third run's `stale_docs` is not 0; any other state's text changes (give the tool `ri` only).

## Rollback
No `--undo`: the stored text comes from the archived bytes, so the way back is another `refresh-extraction ri` from a core without #221 (for example the 12-02 loader core `034a1d5c`): Ramon's call, never yours. The backup file is the second way (restore the rows in one transaction); the RDS restore point you record in 0c is the third. An interrupted run leaves whole bills refreshed and the rest untouched; running it again finishes the rest.

## Not authorized
Any other state; any session other than the tool's default for `ri`; `--session`, `-n`; a rescrape, load or archive of Rhode Island; a `recompute-diff-order ri` commit; any search or embedding refresh; any broker write; any manifest rollout; any ddp-sync restart or rebuild; any LegBot trigger; Voatz.

## What I did not verify
Production counts (everything above is the Mac replica); the 12-02 `stale_docs` of 1,193 and anything new since (the archive does not answer from the Mac); `bills_with_stale_docs` and `diffs_would_change`; that the archived bytes of HB 8482 equal the public file; whether the host's archive read path covers all the documents; whether search or embedding follows a refresh.

Tickets: OPEN-1173, OPEN-665; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
