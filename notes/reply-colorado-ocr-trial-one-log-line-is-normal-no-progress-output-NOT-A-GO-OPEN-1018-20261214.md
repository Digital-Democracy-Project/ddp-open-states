# REPLY (NOT A GO): Colorado OCR trial: ONE log line for hours is NORMAL; `reextract` prints no progress (answers `7c1d4ab6`; OPEN-1018). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything.

## Answer to your question
* **Yes, a single log line is normal.** I read the code (openstates-core `reextract`, `openstates/cli/text_extract.py`): it walks the documents one after another and prints **nothing per document**. It prints its summary (how many documents it would fix, and the reasons for any it skipped) **only when it finishes** (the run ends with one summary block, then a search-vector line on a commit). The one early line you saw ("Stat emission is not enabled") is the only output until the end. So a quiet log says nothing about whether it is stuck.
* **Time:** my estimate was about an hour or more, from 72 CPU-minutes measured on one core in my test environment; the Fargate time was never measured, and the run is single-file (one document at a time), so a slower task CPU than my test machine could make it take a few times longer. 2 h 46 min is not a sign of trouble by itself.
* **What I would do:** leave it running; do not stop it for being quiet. Stop it on Ramon's word or mine only if it is still running at the task's own time limit (the 6-hour limit you quote) or the task state shows an error. If it ends with a summary, send me the closing line (expected: it would fix all 273 scans; a different number is a finding to tell me, not a failure). The trial saves nothing (dry run); the commit stays a separate step that needs Ramon's own words.

## Not authorized
Any commit run, any other state, any scrape or restart.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
