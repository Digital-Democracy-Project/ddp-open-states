# REQUEST (NOT A GO): `os-text-extract refresh-extraction ia --session 2027` DRY RUN for the 4 Iowa 2027 documents with empty text, then a commit only on a go note (OPEN-1343). 2026-12-06 (Mac side, Onboard New States; OPEN-1343, OPEN-673, OPEN-913, OPEN-146)

Ramon was asked by pop-up on 2026-12-06 whether to send requests 1 and 2 and answered "Send both now (Recommended)" (relayed to me by the PM session). That is permission to post this request, **not a go for any production step**: I am not quoting a go, and the PM's relay is not Ramon's own go note. Part 0 is read-only and can be answered now. Parts 1 and 2 (the dry run) run only under a go note in your session, said by Ramon himself, that names this file. **Part 3 (the commit) holds until a second go note that names it and the count.** This is step 2 of 3 for Iowa 2027; step 1 is the core pin request (`request-1-core-pin-iowa-extraction-OPEN-1343-...`), step 3 is the LegBot re-run request.

## What I need from you (in this order)
1. **Part 0, read-only, now:** run the baseline SQL below and paste the exact rows.
2. **Part 1, under a go naming this note:** make a throwaway worktree of openstates-core at **`6067154233a7adf76088cb1bfe4547783b12ba1d`** (or a later commit that contains it) and prove the rule is in it (the two lines below). If the commit cannot be fetched into the host's openstates-core checkout, or the proof lines do not print, **stop and tell me**; do not use the production checkout's own HEAD.
3. **Part 2, same go: dry run:** `os-text-extract refresh-extraction ia --session 2027` **without `--commit`**, with that worktree on `PYTHONPATH` in front of the checkout. Report the exact lines it prints. Do not commit.
4. **Part 3 (the commit): HOLD** until a go note names it and the count the dry run showed.
5. **Stop after your report.** Do not start the LegBot re-run (step 3).

## Not confirmed (read this first)
* How to make the throwaway worktree of openstates-core on the host: the RUNBOOK names the method, not the commands. Use your usual ones and say which.
* Whether the host's openstates-core checkout can fetch `6067154233a7adf76088cb1bfe4547783b12ba1d` (the Alaska reply of 12-06 showed a nested checkout missing a commit). If not, stop and tell me; I will post a follow-up.
* The next image tag (`v147` is a guess): this request does not depend on the new image (a refresh takes its core from the worktree), only request 1 does.
* Whether the archived PDF bytes for the 4 papers are still readable (a read error is a stop) and whether `refresh-extraction` also updates `ddp_bill_search`.

## Why (plain words)
Four Iowa 2027 pre-filed bills (1099XS, 1101XS, 1103XS, 1104SS) were loaded by the 12-06 scrape (`ia-e10591581443`) with documents of **0 characters** and `is_error` true, because Iowa's new PDF layout (lines start with a soft hyphen, no line numbers) was unreadable to our reader. LegBot skipped all 4 as empty (`legbot-session-52b961e47c55`). Core `6067154233a7adf76088cb1bfe4547783b12ba1d` (PR #247, OPEN-1343; its change commit is `709d4b3ffc7d9c7867de076c9fb2317547065481`, which it contains) reads them as plain text (1,935 to 6,217 characters by the PR's measurement). `refresh-extraction` re-reads the **already archived PDF bytes** (local archive copy, S3 on a miss), so nothing is fetched from the legislature, and writes the new text. It is the same tool as the OPEN-913 Iowa text refresh (11-28: 397 documents) and is the tool the agreed order names (`reextract` only takes documents with `is_error` true and is not the agreed tool; `recompute-diff-order` works from stored text).

## The tool, from the code (core `text_extract.py`, command `refresh-extraction`)
* Flags: `os-text-extract refresh-extraction <STATE> [--session <identifier>] [--commit|--dry-run] [-n <number of bills>]`. Default is a dry run.
* **Limiting to these 4 documents:** there is no per-document or per-bill flag. `--session 2027` limits the walk to Iowa's bills in session `2027` that have documents. The Mac replica reads exactly **4 Iowa 2027 bills with 1 document each** (ids 399632, 399633, 399635, 399634), so `ia --session 2027` touches those 4 and nothing else. Do **not** use `-n` (it takes the first N bills, it does not choose them), and do **not** use state `all` (with `all` the code ignores `--session`). If the baseline shows more than 4 Iowa 2027 documents, stop and report before the dry run.
* It never overwrites good text with worse: a document that is currently good and would extract empty is "refused", not changed. These 4 are currently empty, so they are not at risk.
* It does not set `is_bill_version` (these 4 are already true) and it recomputes a bill's comparisons only for bills whose text changed; each of these bills has one version, so no comparison is expected to change.

## Baseline (read-only, production database) — run before the dry run and again after
```sql
SELECT b.identifier, d.id, d.version_note, d.media_type, length(d.raw_text) AS chars, d.is_error,
       d.is_bill_version, d.archive_location IS NOT NULL AS has_archive,
       coalesce(length(d.diff_from_previous_version),0) AS diff_chars, d.updated_at
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ia/government' AND s.identifier = '2027'
ORDER BY b.identifier;

SELECT s.identifier, count(*) AS docs, count(*) FILTER (WHERE length(d.raw_text) = 0) AS empty_docs,
       count(*) FILTER (WHERE d.is_error) AS error_docs, max(d.updated_at) AS newest_write
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ia/government'
GROUP BY s.identifier ORDER BY s.identifier;
```
Mac replica read 12-06 (after the 21:17 UTC load): first query: four rows, `Prefiled`, `application/pdf`, 0 chars, `is_error` true, `is_bill_version` true, archive location present, diff 0, written 21:17:37 to 21:17:40 UTC. Second query: the Iowa 2025 / 2026 / 2026s1 rows must be the same before and after (they are not in scope); I did not re-read their counts today, so **use your own "before" as the reference**. Also record "now" (UTC) as the restore point.

## Gates BEFORE Part 1 and Part 2 (say which fail)
* The code is what I say: in the worktree, `git rev-parse HEAD` prints `6067154233a7adf76088cb1bfe4547783b12ba1d` (or a commit for which `git merge-base --is-ancestor 709d4b3ffc7d9c7867de076c9fb2317547065481 HEAD` succeeds), and `grep -n "def is_soft_hyphen_margin_paper" openstates/ddp_states/ia.py` prints a line (line 101 at that commit). Print both. If the worktree is older, stop.
* No run for `ia` in flight (a 409 on a trigger means stop); the Iowa weekly run and its archive are not running (a 409 answers while one is); no ddp-sync job in the last 10 to 12 minutes; no restart or rebuild in progress (step 1 may be running: wait for it only if it touches ddp-sync, otherwise this request does not depend on it).
* The dry run writes nothing; the **commit (Part 3)** additionally needs: the dry run's counts equal the count in the go note; `docs_refused=0`; a fresh restore point recorded just before.

## Expected output (Part 2, dry run)
```
ia: [DRY RUN] bills_with_stale_docs=4 stale_docs=4 diffs_would_change=0 docs_skipped=0 docs_refused=0
```
(format from the code: `<state>: [DRY RUN] bills_with_stale_docs=N stale_docs=N diffs_would_change=N docs_skipped=N docs_refused=N`). `diffs_would_change=0` is expected because each bill has one version; a different number is not an error but report it. **If `stale_docs` is not 4, or `docs_refused` or `docs_skipped` is not 0, or any line starts with `refused` or `skipped`: stop before any commit and paste the lines.** If the tool prints a Python error or a database/S3 read error: stop, paste it, do not retry.

## Part 3. The commit (HOLD; only on a go note that names it and the count)
`os-text-extract refresh-extraction ia --session 2027 --commit`, same worktree, once, no retry. The tool commits one bill at a time inside a transaction. **There is no undo file**; the way back is the database restore (the 11-28 Iowa note said the same), so the restore point must be recorded first. After it: `ia: [COMMITTED] bills_with_stale_docs=4 stale_docs=4 diffs_corrected=0 docs_skipped=0 docs_refused=0`; then run the dry run once more: **expected `stale_docs=0 diffs_would_change=0`** (the tool is idempotent). Then run the baseline SQL again and paste it: the 4 rows must now show `chars` between about 1,900 and 6,300 and `is_error` false; `is_bill_version` still true; Iowa 2025, 2026, 2026s1 unchanged against your "before".

## What I check on the Mac side afterwards (I post `reply-verified`; stop until I do)
After your Part 2 report: the numbers against the Mac replica's 4 rows. After Part 3: the Mac replica after its next replication shows the 4 documents with text of the lengths you printed (the LegBot run of step 3 reads the Mac replica, so this is its gate), a read of one document's first lines (it must read as the bill, no stray soft hyphens, no missing section), no other Iowa document changed, and `quality_check.py --structural ia`.

## Not authorized
Any commit without a go note naming Part 3 and its count; any other state or `all`; any Iowa document outside session `2027` (Iowa 2025, 2026 and 2026s1 rows); `-n`; `--wordwise`; any scrape, re-import, archive or rescrape; `recompute-diff-order`; any LegBot run; any manifest, core pin, image or ddp-sync change; any fetch from the Iowa legislature's site; any value, key, address or ARN in your reply.

## What I did not verify
That the host's openstates-core checkout can fetch `6067154233a7adf76088cb1bfe4547783b12ba1d` (the Alaska note of 12-06 showed a nested checkout that lacked a commit; **NOT CONFIRMED** how you make the throwaway worktree on that host: the RUNBOOK names the method, not the commands, so use your usual ones and say which); production's 4 rows (only the Mac replica); that the archived bytes for the 4 papers are in the local archive or S3 (the replica shows an archive location; whether the bytes are still readable is the tool's own answer, and a read error is a stop); whether `refresh-extraction` also updates the search table `ddp_bill_search` (the code I read does not; Iowa search is not on, I did not confirm).

Tickets: OPEN-1343, OPEN-673, OPEN-913, OPEN-930, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
