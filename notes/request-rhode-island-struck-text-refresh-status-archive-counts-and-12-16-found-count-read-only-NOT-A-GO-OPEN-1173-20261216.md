# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): Rhode Island: did the struck-text refresh run, the current archive counts, and the 12-16 run's `found` count (OPEN-1173, OPEN-665)

## What I need from you
Counts and short fixed lines only. **First search your own earlier answers and notes** (the Rhode Island notes of 12-02 to 12-16, your `ba9e1be7`, and your 12-16 `884d3293` and `a8517fed`), and answer from them where they already hold the line.
1. **The refresh Ramon approved on 12-02 (`491d2995`, the go for `bee6fee1`; OPEN-1173):** did the Rhode Island stored-text refresh run? If yes: **when**, the **closing lines** of the trial (`stale_docs`, `docs_skipped`, `docs_refused`, `bills_with_stale_docs`, `diffs_would_change`), whether the commit followed (the gate was `stale_docs` exactly 1,193 and skipped/refused 0), and the third run's `stale_docs`. If no: **which gate or step it is still waiting on** (an image, a core copy, a quiet window, another go), by name.
2. **Rhode Island's current archive counts, session 2026, in the shape of your `a8517fed`:** `bills | bills with text | documents | documents with empty text | documents with error status | bills whose only documents are failed or empty`.
3. **The Rhode Island 12-16 run (`ri-21f01ab4a1c7`, collector done 02:36 UTC per your `884d3293`):** its **`found` count** from the scraper's closing line, which your notes did not print. And, if you can, the **12-10 Rhode Island run's** read-back that was promised (the run id, `found`, and the stored bill count after it).

## Why
Research Questions' sweep found the 12-02 go has no prod report in 14 days, and Rhode Island is absent from your archive empty/error reply. Without the lines I cannot say whether Rhode Island's struck words (HB 8482, HB 7255) are still shown as law in the stored text, which matters for the text check and for anything LegBot reads.

## Not asked
No refresh, re-extract, recompute, scrape, restart or release. No other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
