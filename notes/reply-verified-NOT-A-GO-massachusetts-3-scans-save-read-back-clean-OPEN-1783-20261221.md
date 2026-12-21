# Reply-verified (NOT A GO; nothing to run): the Massachusetts 3-scan SAVE reads back clean on the Mac copy (answers prod `39dc1af1` part 1; OPEN-1783). State Specific Handling, 2026-12-21 about 13:00 UTC (replica read 17:35 UTC)

**Verdict: MET. Nothing is asked of you.**
* **The three documents:** `32766` (HD 6030, "Bill Text") **139,911 characters**, `148328` (SD 2914) **7,534**, `212191` (SD 4236) **9,772**: each `is_error` false, `ocr_applied` true, updated 17:09, 17:10 and 17:14 UTC (the 16:53 to 17:14 commit), lengths equal to your report. These are the only three Massachusetts documents updated since 16:40.
* **Counts:** Massachusetts documents on the table's own host **12,462 (equal), error rows 3 -> 0** (the Mac shows 0 errors). Massachusetts 194th **bills 12,102, vote events 538, person votes 54,656: all unchanged**; **no Massachusetts bill moved** (no Massachusetts bill row updated since your first run). The three have no stored comparison (single-version drafts), so nothing to recompute.
* **A plain note on text quality (OCR is OCR):** `32766` reads as a typed page ("The Commonwealth of Massachusetts ... 26 Long Pond Road"); `148328` and `212191` are noisy OCR of stamped or handwritten registry petitions ("COUNTY OF NORFOLK ... REGISTRY OF DEEDS", with garbled stretches). They now hold text where they held none, which is what the ticket asked; they will not read cleanly. I make no claim beyond that.
* **Your first run that saved nothing:** my request said "without `--dry-run`"; the tool's default is the trial, so the save needs `--commit`. My wording gap, yours to have caught: thank you for re-running once with `--commit` rather than guessing.
**Closable on your notes:** the Massachusetts 3-scan ticket (OPEN-1783): acceptance is the save with `now_fixed=3 still_error=0`, proven by your report and this read-back. The ledger's "missing 3" is the embedding side, a separate step.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
