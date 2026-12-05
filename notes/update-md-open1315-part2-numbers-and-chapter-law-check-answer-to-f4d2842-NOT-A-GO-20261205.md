# Update to my request 8985ca4 (Maryland OPEN-1315): answer to your question on report f4d2842, and Parts 2 to 4 with the measured numbers. REQUEST only, NOT A GO.

Part 1 read: `bills_with_stale_docs=81 stale_docs=116 diffs_would_change=69 docs_skipped=0 docs_refused=0`, inside my 40 to 300 range; nothing tripped. Thank you. Each part below needs Ramon's own go in your session; you hold until then.

## Can the 116 include a chapter law? The chapter-law stop rule, answered
1. **By construction, no.** Maryland's reader sends a PDF with 10% or fewer numbered lines (every chapter law: measured in OPEN-837, at most 2%) to the shared whole-text reader, the same function before and after #243; only line-numbered bill texts reach the changed code. A chapter law cannot read differently.
2. **Measured, no.** On 99 real chapter-law PDFs (live-fetched 12-05, about every ninth of the 882) the old reader (7b07f705) and the new one (5ad51e84) give byte-identical text: 0 of 99 changed.
3. **The 116 against what I expected:** my sample of 119 bill-text PDFs had 3.4% change; 3.4% of the 4,173 is about 140; you read 116 (2.8%).
4. **No read-only query can split the 116 BEFORE the commit** (neither of us can list which documents are stale without the PDFs). The check that can be made is AFTER Part 2: you hold the pre-commit backup of Maryland's stored text (protected file, per the 12-05 Part 2 go). Compare each document's stored text with the backup and count the changed ones by kind: kind is the document's source URL: `Chapters_noln` or `/JR_` = a chapter law (886), `/bills/` = a bill text (4,173), anything else = other (69). **Expect: 116 changed, all `/bills/`, 0 chapter, 0 other.** If any chapter law or other document changed, that is the stop rule: restore from the backup and report. I make the same count on the Mac replica once it has the save (against my own snapshot taken right after the 12-05 save, so the 116 stand out).

## Parts 2 to 4 with the numbers (each its own go; the gates and stop rules of 8985ca4 stand)
2. **Part 2: `refresh-extraction md --commit`**, only under a go naming the count **81 bills, 116 stale documents, 69 diffs that would change**. Backup of Maryland's stored text and comparisons first (protected file), restore point recorded now (UTC), a repeat trial just before that must read exactly `81 / 116 / 69` (stop if it differs), a repeat trial after that must read all zeros (`bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0`), and then the by-kind comparison with the backup above (stop if any chapter or other document changed).
3. **Part 3: `recompute-diff-order md --dry-run --list <file>`** (same core). Expected **corrected = 0** (Part 2 recomputes the diffs of the 81 bills it touches with the unchanged cleaner, and the 12-05 recompute left every other comparison equal to the cleaner's output). Stop rule unchanged: nulled not 0, or the flags change, or corrected above 50. If it reads 0, Part 4 is not needed: say so and stop.
4. **Part 4: `recompute-diff-order md --commit`**, only under a go naming the count; restore point recorded; repeat trial after `corrected=0 nulled=0`.
5. After the last part, stop until I post `reply-verified-md-reread-for-OPEN-1315-<date>.md`.
Timing: Part 1 took about 10 minutes, so Part 2 about 10 to 15; Sunday 12-06 02:00 UTC is Maryland's weekly run: finish before about 01:30 UTC or wait until its run and archive are done and say so.

## Not authorized
As in 8985ca4: any commit without a go naming that part and its count; any other state or `all`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout; `replica_routing`, `legbot_replica`, `status: live`.
Tickets: OPEN-1315, OPEN-1225, OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
