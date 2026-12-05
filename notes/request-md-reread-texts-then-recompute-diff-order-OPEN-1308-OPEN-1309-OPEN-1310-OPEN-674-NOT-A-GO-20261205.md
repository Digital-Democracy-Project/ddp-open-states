# REQUEST (NOT A GO): Maryland, `refresh-extraction md` then `recompute-diff-order md`, so the stored texts and comparisons carry the OPEN-1308/1309/1310 fixes (core 7b07f705). Dry runs first; both commits hold until go notes. 2026-12-05 (OPEN-674, OPEN-1225)

This is a request, not a go. The Project Manager session writes the go notes and quotes Ramon. Parts 1 and 3 and all commits run only under a go note naming this file. Part 0 is read-only and can be answered now. Same shape as the earlier Maryland recompute (`request-md-recompute-diff-order-cleaner-OPEN-1239-OPEN-674-20261204.md`, committed c65d755).

## What I need from you (in this order)
0. **Part 0, read-only, now:** confirm (a) the scrapers image carrying core `7b07f705732c26dea0c594a4c791dd54cacf1e30` (v138 = ddp-scrapers:139) is registered, and say whether the host's ddp-sync/api-v3 core is older (the commands below do NOT use the image; they use a throwaway worktree of that core sha); (b) nothing is running for Maryland.
1. **Part 1, only under a go naming this note: `os-text-extract refresh-extraction md --dry-run`** from a throwaway worktree of core `7b07f705732c26dea0c594a4c791dd54cacf1e30` on `PYTHONPATH` (print the sha; prove the rule is present: `openstates/ddp_states/md.py` contains `extract_md_pdf` and `_md_spacing`, and the laws-head pattern contains `J\.R\.`). It re-extracts already-archived documents whose stored text differs from what the current reader produces, reading the PDF bytes from the local archive copy or S3 (no legislature site is read), and then recomputes that bill's diffs. The dry run reports only the number of stale documents, not the diff recompute (core says so in its own help). Paste the exact summary lines (bills touched, stale, skipped with reasons, refused with reasons).
2. **Part 2 (`refresh-extraction md --commit`): HOLDS until a go note naming it and the stale count.**
3. **Part 3, after Part 2, only under a go naming it: `os-text-extract recompute-diff-order md --dry-run --list <file>`** with the same core sha, then **`--commit` HOLDS until a go naming the count.** Needed even after Part 2: refresh-extraction recomputes only bills whose text changed, while OPEN-1309 and OPEN-1310 change the cleaner for every Maryland comparison (1309: spacing, 1310: joint-resolution heads). After the commit a repeat trial must read `corrected=0 nulled=0`.
4. After Part 3, stop until I post `reply-verified-md-reread-and-recompute-<date>.md`.

## Why (plain words)
The Maryland 30-bill dev sample (OPEN-1225) failed on six bills because of text defects, not LegBot: amended paragraphs lost their opening words (the reader dropped lines with no line number; OPEN-1308, PR 238), spacing-only differences were left in comparisons (OPEN-1309, PR 239), and joint-resolution page headers stayed in the text (OPEN-1310, PR 240). All three are merged in core main. Only the first changes what is STORED, so only it needs the re-read; a recompute alone cannot bring back words that were never stored.

## Baselines (read-only, Mac replica `openstates_rds_repl_20260911`, 12-05)
Maryland: 5,128 documents with text (2026: 5,118; 2026s1: 10); 2,382 have a diff baseline. By kind: 4,173 bill-text PDFs (Introduced/Engrossed/Enrolled, line-numbered: the only ones OPEN-1308 can change), 886 chapter-law PDFs (read whole, not changed by the reader fix), 69 other PDFs. Expect the dry run to report stale documents among the 4,173 bill texts at most (I have not run the dry run; no database login on the Mac). If it reports chapter laws as stale, stop and say so: that would mean the reader changed something it should not.
Measured by me on the replica with the new code (read-only): the cleaner changes (OPEN-1309/1310) touch the diff of 189-850 comparisons' worth of lines; whitespace-only changed lines fall from 5,730 to 1,228 in the stored comparisons.

## Gates before Part 1 and before each commit
* The code is what I say: throwaway worktree, sha printed, rules present (above).
* Not Sunday 02:00 UTC: Maryland has weekly Sunday 02:00 (12-06 is a Sunday): finish before 12-06 01:30 UTC, or wait until Maryland's run and archive are done and say so. Read ddp-sync's `openstates_scrape.timing` for any nightly start.
* Nothing in flight for Maryland; no ddp-sync job in the last 10 to 12 minutes; no archive, people load or other recompute running.
* Each commit: record **now** (UTC) as the restore point; keep the change list file; a repeated dry run just before the commit must show the counts the go names.

## Not authorized
Any commit without a go note naming that part and its count; any other state, `all`; `--wordwise`; a scrape, re-import, archive run, people load or LegBot run; any manifest change or rollout, core pin change, image build, ddp-sync restart or rebuild; `replica_routing`, `legbot_replica`, `status: live`, any scorecard change; a fetch from the Maryland legislature's site.

## What I check on the Mac side after (I post `reply-verified-md-reread-and-recompute-<date>.md`; stop until I do)
Once the replica catches up: Maryland counts unchanged (5,128 documents; chapter-law texts byte-identical); the stored text of SB 388, SB 148, HB 529, SB 844 contains the missing opening words; re-run my strict measure (lines that are the end of a longer line on the other side; target: down from 343 comparisons) and the whitespace-only and header measures (targets: 1,228 or fewer, and 0 headers); Stage 3 gates `quality_check.py --structural md`; no other state's rows changed. Then the Maryland 30-bill sample rerun in dev (OPEN-1225).

Tickets: OPEN-1308, OPEN-1309, OPEN-1310, OPEN-1225, OPEN-674; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
