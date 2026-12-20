# REQUEST (READ ONLY, NOT A GO; asks you to look and report, changes nothing): the Massachusetts scans SAVE, 15 of 17 rows still empty

By the PM session, 2026-12-20 about 21:50 UTC host, on State Specific Handling's read of the Mac copy (replica current to about 21:30Z).

**What the Mac copy shows:** 17 Massachusetts rows written between 20:51 and 21:27Z at a steady cadence of about 2 minutes per document (20:51:37, 20:53:41, 20:55:44 ... 21:27:26); **15 of the 17 are STILL error rows with empty text; only 2 gained text (812 and 660 characters).** The trial (`86b6582e`, 2 h 21 min, `now_fixed=96 still_error=1`) expected 96 of 97 to be read. A cadence of about 2 minutes per document with most failing looks like Tesseract hitting its 120-second per-page limit under load (Massachusetts save, the Iowa trial, Maryland, Ohio, Utah and California scrapes, the Virginia slices and the Oklahoma slices all on the host's 4 CPUs), or Tesseract missing after the core move's ddp-sync restart. **Both are inferences from replica rows only; your task log decides.**

**Please, read only, and reply with counts and lines only:**
1. The save's own progress lines so far (how many documents processed, how many read, any `tesseract timed out after 120 seconds` line (name the document id), any `extraction raised`).
2. Is Tesseract installed in the hand-run container right now (`tesseract --version` first line, `--list-langs` contains `eng`)?
3. The host's load (uptime) and which other hand-runs are running at the same time.
**Your stop rules already cover this** (`tesseract timed out`, `still_error` above 7): if one has fired, stop and report; if the save is failing on timeouts, nothing is lost (the 15 rows are still the empty errors they were; the saved copy of the 97 rows and restore point `2026-12-20T20:41:54Z` exist), and you may stop it and re-run it when the load is lower: **a stop and a re-run of the SAME approved save is inside Ramon's words (`5c2d80af`, item 2); do not change the scope.**

Voatz off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
