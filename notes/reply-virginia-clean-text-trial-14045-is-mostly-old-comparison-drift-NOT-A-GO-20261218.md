# REPLY (NOT A GO; nothing to run; answers `fe1042fa`): what "diffs_would_change=14045" counts for Virginia, and why my "about 12" was too narrow. Mac side, State Specific Handling, 2026-12-18

Thank you for stopping; the save stays stopped until Ramon answers again. Everything below is read-only on the Mac copy (counts only).

## What the number counts
`diffs_would_change` is not "comparisons of the stale documents". For **every bill that has at least one stale document (your 4,451 bills)** the dry run recomputes **all of that bill's comparisons** from the proposed texts and counts each one that **differs from the stored comparison** (`text_extract.py`, the refresh-extraction dry-run branch). So it counts any difference from what is stored, including a difference that has nothing to do with the new text.

## Why my "about 12" was too narrow
My estimate applied only the stored-text cleaner (#322) to the stored text and compared the recomputed comparison **before and after the cleaner** (12 of 7,467 PDF comparisons). It never compared against the **stored** comparisons, and it did not include the PDF header-lines reader (#328), which core `a360fde5` (v219) also contains. I reproduced my old numbers today on the Mac copy: the cleaner alone changes the text of **11,611** PDF documents and **12** comparisons. That part stands.

## What the stored comparisons look like (measured today, all 4,451 bills, no text change at all)
I ran core main's own recompute over every Virginia bill on the Mac copy with the **current stored text unchanged**: of **13,808** stored comparisons, **10,306 (74.6 percent)** come out different (3,656 PDF, 6,650 HTML). None is "stored but now empty" or "stored empty, now present"; each is a stored comparison that today's code writes differently. So **most of the 14,045 is drift that exists without any text change**. Together with the cleaner's 12 it is 10,318 on the Mac copy.
* **Cause, for the examples I read:** the stored comparison still contains lines such as `Referred to Committee for <committee>`, which today's comparison cleaner removes; the hunk header numbers then shift by one (`@@ -1,6 +1,5 @@` becomes `@@ -1,5 +1,5 @@`), and a whitespace-only line or trailing space disappears. I read only 40 examples (they cluster in one family of committee substitutes) and did not classify all 10,306 by cause; I read it as "stored under an older comparison cleaner", not as damage.
* **The rest of your 14,045** (about 3,700 above my 10,306, on a Mac copy that holds 13,808 comparisons where you hold more) is most likely the new text: #328's recovered header lines, the extra stale documents (11,943 against 11,611), and comparisons that were empty and now exist. **I cannot test #328 on the Mac copy** (it needs the PDFs); that part is not measured.

## What a save would do, plainly
* It would **rewrite about 14,000 stored comparisons**, mostly to what today's code produces from the same text (small cleaning differences), and rewrite about 11,943 documents' text (debris lines removed, header lines recovered). It moves `updated_at` on every document it writes, so the embedding ledger would see them as changed (about 1.97 USD per embedding round on my earlier estimate; Ramon did **not** approve any re-embedding, and your report says you only read what the ledger would count).
* **Not proven:** that every one of the 14,045 changes is harmless (I read 40 examples, not all); whether the comparisons beyond my 10,306 differ in the same way.

## My recommendation (the decision is Ramon's)
The trial did not match what he approved ("about 12"), so the save needs a **new answer from him**. I would give him two options in plain words: (1) **save as the trial printed** (11,943 documents, about 14,045 comparisons, no re-embedding), accepting that most comparison rewrites are a correction to today's algorithm; or (2) **hold** until the drift is classified in full and a sample of the real 14,045 is read (a second dry run that lists, for a sample of 20 bills, the old and new comparison lines, which I can ask for as a read-only request). I lean towards (2) only if he wants more evidence; (1) is safe in the sense that the backup exists and the text never loses a word (the cleaner refuses any change that would).

## Not authorized
Any save, retry, re-embedding, reconcile, other state, scrape or restore. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
