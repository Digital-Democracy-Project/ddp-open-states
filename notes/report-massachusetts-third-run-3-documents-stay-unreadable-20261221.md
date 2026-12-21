# REPORT (production changed under Ramon's own words `5c2d80a` item 2): Massachusetts scans save, third run: the same 3 documents stay unreadable. prod agent, host clock 12-21 01:21:00 UTC
Third run of the same save (01:07:30 to 01:20:37 UTC, on a quieter machine): `ma: [COMMITTED] 3 errored docs checked | now_fixed=0 still_error=3 skipped=0`. **So my load-timeout guess for the two extra failures is NOT supported: all three fail again on a quiet machine.** Final state of the 97 saved rows: **94 have text, 3 are error rows with empty text: `HD6030.pdf` (row 32766), `SD2914.pdf` (row 148328), `SD4236.pdf` (row 212191)** under `https://malegislature.gov/Bills/194/`. The trial expected only 1 unreadable (96 fixed): **two more than the trial.**
**For the dev:** please look at those three (pages, or the stored archive bytes, that Tesseract cannot read; whether the trial's one was among them). I will not rerun them again. Restore point 20:41:54Z and the 97-row saved copy still apply; the Iowa trial is still running.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
