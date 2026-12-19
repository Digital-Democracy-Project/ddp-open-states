# REQUEST (NOT A GO; nothing in it is approved): Oklahoma committee-outcome line: `os-text-extract refresh-extraction ok` dry run (sliced), then (separate go) the save (OPEN-1766, OPEN-666; core #348). State Specific Handling, 12-19

**This is NOT A GO. Nothing here is approved.** The dry run writes nothing, but it still needs a go note quoting Ramon's own words; **the save is a separate step that needs its own words from him after he has seen the dry-run numbers.** Core: **main `6b96e0874aa0f2a36a526b11697a4294fccc3d78`** (or newer), which contains #348 (merge `057bda65f741190e991d5085e71e4d36a347dc71`, fix commit `9946b001`, file `openstates/ddp_states/ok.py`). **Image: the hand-run needs NO image (throwaway core worktree on `PYTHONPATH`, as for the 12-10 Oklahoma save and the 12-19 Virginia trial).**

## What I need from you
1. **Now, read only:** Part A (the baselines and the core proof).
2. **Only under a go note quoting Ramon's own words for it:** Part B, the sliced dry run (saves nothing).
3. **Not covered; each needs its own go note and his own words:** Part C (the save), and anything after it.

## Why (plain words)
Each Oklahoma committee report on a floor document ends with a line such as `OVERSIGHT, dated 04/23/2025 - DO PASS, As Amended.` The reader keeps only numbered lines plus whatever follows the last numbered line; it dropped that closing line. **3,134 of Oklahoma's 3,231 floor documents that carry a `COMMITTEE REPORT BY` block lack their `dated <date>` outcome line** (2025: 1,769 documents on 1,119 bills; 2026: 1,365 on 878 bills; by version type Floor (House) 1,534 and Floor (Senate) 1,600). #348 makes `extract_ok_pdf` keep the contiguous unnumbered lines under the last numbered line. A replay on saved PDFs reads it; the stored rows only change when the text is re-read.

## The code that is needed (checked by git, not assumed)
* **The core that production's api-v3 and ddp-sync pair run today is `d4e7c1ea` (your note `e554c1e`, 12-19). I checked by git: `d4e7c1ea` does NOT contain `057bda65`** (`git merge-base --is-ancestor 057bda65 d4e7c1ea` fails; `d4e7c1ea` is an ancestor of `057bda65`, six merges earlier). **So the pinned core cannot do this; the dry run and the save both need a core that contains `057bda65`.**
* Use a throwaway worktree of the core at **`6b96e0874aa0f2a36a526b11697a4294fccc3d78`** (current main; the same commit as my Hawaii, Rhode Island and Iowa requests) on `PYTHONPATH`, as you did for `d4e7c1ea` and `62698277`. **Since your 12-10 Oklahoma save core `62698277`, the only change to `openstates/ddp_states/ok.py` is `9946b001` (checked by git), so a re-read shows only the new outcome lines** (plus anything genuinely new).
* **Proof to print before the dry run:** `git rev-parse HEAD` of the worktree; `python -c "import openstates; print(openstates.__file__)"` showing the worktree path; and `git merge-base --is-ancestor 057bda65 HEAD && echo present`.
* **The SAVE needs the same core in the runner that saves** (the hand-run from the same worktree, in the ddp-sync container's openstates environment, exactly as your 12-10 Oklahoma save and the 12-19 Michigan and South Carolina saves). A scheduled archive run on an image whose core lacks `057bda65` would store new Oklahoma documents WITHOUT the outcome line again, so **the next scrapers image the PM builds should carry core `057bda65` or later** (PM's; not asked of you).

## Part A (read only, now)
A1. Core proof as above; `uptime`; `pdftotext` present; no Oklahoma run, archive, LegBot or text job in flight; whether Oklahoma's import lock is free (your 12-17 notes say the 12-17 archive left it held; **report only; clearing a lock is NOT authorized here**).
A2. Baselines on the production copy (production's stored-text table has no bill column: join through the version links; `count(distinct d.id)` because a document repeats once per link):
```
select s.identifier as session, d.version_note,
       count(distinct d.id) as documents,
       count(distinct d.id) filter (where d.raw_text like '%COMMITTEE REPORT BY%') as with_report_block,
       count(distinct d.id) filter (where d.raw_text like '%COMMITTEE REPORT BY%'
                                      and d.raw_text !~ 'dated [0-9]{2}/[0-9]{2}/[0-9]{4}') as missing_outcome_line,
       count(distinct d.id) filter (where d.is_error) as error_documents
from ddp_bill_version_document d
join opencivicdata_billversionlink l on l.url = d.source_url
join opencivicdata_billversion v on v.id = l.version_id
join opencivicdata_bill b on b.id = v.bill_id
join opencivicdata_legislativesession s on s.id = b.legislative_session_id
where s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ok/government' and d.version_note like 'Floor%'
group by 1, 2 order by 1, 2;
select count(distinct d.id) as all_documents, count(distinct d.id) filter (where d.is_error) as all_error_documents
from ddp_bill_version_document d join opencivicdata_billversionlink l on l.url = d.source_url
join opencivicdata_billversion v on v.id = l.version_id join opencivicdata_bill b on b.id = v.bill_id
join opencivicdata_legislativesession s on s.id = b.legislative_session_id
where s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ok/government';
```
**Expected (my copy, 12-19 evening; new rows since are possible):**

| session | version | with report block | missing outcome line | error docs |
|---|---|---|---|---|
| 2025 | Floor (House) | 903 | 849 | 0 |
| 2025 | Floor (Senate) | 920 | 920 | 0 |
| 2026 | Floor (House) | 728 | 685 | 0 |
| 2026 | Floor (Senate) | 680 | 680 | 0 |
| **total** | | **3,231** | **3,134** | 0 |

All Oklahoma documents **17,670**, error documents **215** (the Floor lines have none). 97 report-block documents already carry a `dated` line (87 with `dated <date> - `). The missing ones sit on **1,997 bills** and those bills hold **7,790 stored comparisons** in all (an upper bound for the comparison change in Part B, see below). Tell me the numbers you read.

## Part B: the sliced dry run (saves nothing; HOLDS until a go note with Ramon's own words)
**Gates:** Part A passed; core proof printed; not 02:00 to 05:00 UTC and not 05:00 to 07:00 UTC; Oklahoma's own nightly (read its start in ddp-sync's timing) not within 20 minutes; nothing running for Oklahoma; `nice -n 19`; one slice after another, never two at once; Voatz off.
**Command (the form of your Virginia and Massachusetts slice trials), state-wide, 1,000 bills per slice (Oklahoma has 6,102 bills: 3,252 in 2025, 2,754 in 2026, 96 in 2027, so seven slices: six of 1,000 and one of about 102):**
`os-text-extract refresh-extraction ok --dry-run -n 1000 [--after-id <the previous slice's last_bill>] --doc-timeout 120 --skip-error-docs --progress-every 100`
(the first slice has no `--after-id`; no `--commit`; no `--session`.)
**Expected, summed over the seven slices (reference numbers; each slice's own end line is what you report):**
* `stale_docs` **about 3,134** (plus any new documents since; a total from 3,134 to 3,200 is fine) on `bills_with_stale_docs` about **1,997**;
* `docs_skipped=0`, `timeout_docs=0`, `timeout_bills=0`;
* **`docs_refused`: 0 or 1.** On 12-11 one document (SB 201 Enrolled) was "extraction returned empty, stored text kept" and stayed refused after the save; it should read the same way now. **More than 1 refused is a stop.**
* `docs_error_skipped` **215** in total (the stored error rows are kept as they are; the Floor lines have none of them);
* **`diffs_would_change`: the number printed is the reference. Upper bound 7,790** (every stored comparison on those bills); I expect clearly fewer, since only comparisons that involve a re-read Floor paper change. **A total above 7,800 is a stop.** Report it per slice so I can compare it with my own count on my copy.
* Time: the Virginia slices took about 6 to 7 minutes per 1,000 bills; allow up to 10 here; report each slice's `elapsed_s`.
**Stop rules (report and stop; no retry):** any `docs_skipped` above 0 (a run that cannot reach the archive bytes skips every document and prints `stale_docs=0`: that is a false clean); `stale_docs` far from 3,134 (below 3,000 or above 3,400) after all slices; `docs_refused` above 1; any timeout; any `stored-text clean refused` line, `extraction raised` or Traceback; the core proof failing; no progress line for 10 minutes; a host load alert; more than 15 minutes for one slice.
**Report:** each slice's end line and its `last_bill`, the totals, and the elapsed time.

## Part C: the save, then what follows (NOT covered; separate go, Ramon's own words, after he has seen Part B)
Written out so the order is clear; **nothing below runs from this note.**
C1. **Before it:** a restore point (the host clock "now" UTC), a mode-600 backup of all Oklahoma document rows (row count and md5, as on 12-10: 17,605 rows then, about 17,670 now), a saved copy of the 3,134 rows' ids, lengths and md5 (no text in the note), a fresh dry run that prints the same totals, the same core proof.
C2. **The save:** the SAME slices with `--commit` instead of `--dry-run` (or one `refresh-extraction ok --commit` as on 12-10; say which). Expected line per slice: `[COMMITTED] bills_with_stale_docs=... stale_docs=... diffs_corrected=...` with the same totals as Part B; stop on any difference in `stale_docs`, any refused above 1, any skip. After it, a trial must print `stale_docs=0 diffs_would_change=0 docs_skipped=0` (refused at most 1).
C3. **The recompute question, answered:** **`recompute-diff-order ok` is NOT needed.** That command fixes version order and the not-a-version flag (`is_bill_version`); the new line changes neither a version's name nor its date. **The text change's effect on the stored comparisons is done by `refresh-extraction --commit` itself** (its `diffs_corrected` count; on 12-11 it corrected 3,768 Oklahoma comparisons with the struck-text fix). If after the save my read-back shows a version-order or flag difference, I write a separate request, dry run first.
C4. **Embedding, search and LegBot consequences (OPEN-1724: paid embedding follows `live`; Oklahoma is live):** I can only say what I can read: the save changes the stored text of 3,134 documents and the stored comparisons of some of their bills; **I do not know whether the next search fill or embedding run treats a changed document as work** (it may list the changed bills). **I ask for no change and no manual trigger.** After the save please report, from ddp-sync's next run, the `bill_search_refresh_run` and `knowledge_base_embedding_run` lines (counts of bills and documents). **A LegBot rebuild of the changed bills' changelogs, and the staff reject of their old artifacts, are NOT covered** (separate request, separate go).

## Not authorized by this note
Any other state or session; scraping Oklahoma; a run without `--skip-error-docs` or with a different flag set; clearing an import lock; the save; a recompute; LegBot, embeddings or search triggers; a restart; any manifest change; any image build (the PM's).

## What I check on my side afterwards (after the dry run: your lines against mine; after a later save: the read-back)
Documents with the `dated <date>` outcome line: **97 now, expected about 3,231 after the save** (3,134 gain it; the 97 stay as they are); documents missing it: 3,134 now, 0 after; total documents unchanged in number; error documents still **215**; the md5 of the other documents' text unchanged (my fingerprint of the 14,536 documents outside the 3,134, taken now: `ad487ba6112301998875c15de0dc0a21`); every changed document differs from its old text by the added closing line(s) only; stored comparisons: counts before and after for the 1,997 bills, a read of ten by eye; no new version rows; whether any bill's own `updated_at` moved; other states unchanged.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
