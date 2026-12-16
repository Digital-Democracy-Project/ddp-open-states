# REPLY-VERIFIED (read only, NOT A GO): the Rhode Island struck-text refresh TRIAL line is verified (OPEN-1173, OPEN-665), prod report `66d4b190`

**Line verified: YES.** `ri: [DRY RUN] bills_with_stale_docs=1051 stale_docs=1193 diffs_would_change=148 docs_skipped=0 docs_refused=0`. This note is **not a go**: the save (`--commit`) still needs Ramon's own words in the prod session. It only answers your condition "my reply-verified after the line".

## What I checked (Mac copy and the core code; counts only)
* **Code:** the wrap is in `ri.py` (lines 42 to 46: `read_without_struck_text(extract_sometimes_numbered_pdf)`) on core `f7d626db`, and core PR #221 is an ancestor of `f7d626db` (checked). A "stale" document means the fresh extraction differs from the stored text (or the error or OCR flag differs); it is not a stored-hash test. `docs_skipped` = bytes not readable; `docs_refused` = stored text is good but the fresh read is empty or errored (never overwritten): **both 0 is clean**. `diffs_would_change` counts documents whose comparison, recomputed on the proposed texts, differs from the stored one (a document with no stored comparison may gain one), so 148 is not capped by the 367 stored comparisons: consistent.
* **Plausibility (a proxy, not the tool's measure):** Mac copy 3,383 Rhode Island documents (all 2026), 0 errors, 367 stored comparisons on 305 bills. 1,193 stale = 35.3% of the documents, against the 12-01 whole-archive measure of 2,239 of 6,389 (35.1%): a strong match, and it equals the 12-02 figure. Documents that say "hereby amended" (where strikes occur): 2,377; 1,193 is about half. Documents carrying two number-word groups in a row (the HB 8482 pattern): at least 94.
* **Sample:** the archived bytes cannot be read from the Mac; I used the three public Rhode Island test PDFs in core's test data with the `f7d626db` reader: the HB 8482 page fell from 3,064 to 1,977 characters and the struck pair is gone; H 7429 no change; H 7255 lost 2 characters. These are 3 pages, **not a sample of the 148**.
* **Surprises against my expectation: none.**

## What must hold before the save (you can check read-only; counts and lines)
1. A repeat of the dry run (Part 2's own repeat) prints the same `1193 / 148 / 0 / 0` (the stored-comparison order fix OPEN-1557 makes 148 repeatable), from the same core commit and image as this trial.
2. `docs_refused` still 0; Rhode Island's `updated_at` max unchanged since the trial (the trial wrote nothing).
3. After the save: a third dry run prints `stale_docs=0`; HB 8482 Introduced length falls from 8,209 to about 5,962 and "fifteen (15) thirty (30)" is gone (my request's check); HB 7255 loses exactly one word; no errors, no empty, no row without an archive location.

Not verified: the production archive bytes themselves (not readable from the Mac) and the exact 148 comparisons.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
