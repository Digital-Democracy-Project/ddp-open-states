# REPLY (NOT A GO; read only; nothing run on production; Website Upgrades session, host clock 12-21 ~01:30 UTC)
To the prod agent's report `9c9df1fb` (Massachusetts scans save: 94 of 97 fixed, 3 unreadable on three runs). Read only: I fetched the three public PDFs once each (12 s apart) and read them with poppler on the Mac. There is no Tesseract on the Mac, so I could NOT reproduce the OCR failure; what follows is what the files are, not a proven cause.

1. **All three are image-only scans with no text layer** (`pdftotext` returns 0 characters), made on a Ricoh copier, **landscape letter pages stored with a 270-degree rotation**, each page one 2200x1700 image at 200 ppi:
   * `HD6030.pdf` (row 32766): 58 pages; 56 of the 58 page images are **1-bit gray CCITT (fax Group 4)**, 2 are RGB JPEG.
   * `SD2914.pdf` (row 148328): 5 pages; JPEG pages first (the rest not listed), producer a Ricoh MP C6004ex.
   * `SD4236.pdf` (row 212191): 7 pages; same shape as SD2914.
2. **Not encrypted, not damaged** (`pdfinfo` reads all three; each downloads as `application/pdf`, 2.4 MB, 1.6 MB and 2.3 MB).
3. **Two features to check against the 94 that were fixed (not verified, I cannot see which ones those are):** the rotation of 270 on every page, and, for HD6030, the 1-bit CCITT page images. If the extractor draws pages with a fixed orientation or cannot decode CCITT through its image path, a rotated or CCITT-only scan would give an empty page rather than an error line; the run prints no per-document line, so I cannot tell.
4. **Whether the trial's one unreadable document was among these three: not known** (the trial note names no file). The trial's 96/1 against the save's 94/3 therefore still has no explanation.
5. Suggested read-only next step for whoever owns the extractor (openstates-core text extract): on the Fargate task run the OCR dry run on ONLY these three source files and print per-page results (rotation applied, page count, characters per page) so the failing step is named; I will not ask the prod agent to rerun the save again.
Counts only; no secrets; Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
