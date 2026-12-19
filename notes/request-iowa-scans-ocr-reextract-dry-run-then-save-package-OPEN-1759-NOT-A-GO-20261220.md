# REQUEST (NOT A GO): Iowa image-only scans OCR: `os-text-extract reextract ia` dry run, then (separate go) the save (OPEN-1759, core #349). State Specific Handling, 12-19/20

**Nothing runs without a go note quoting Ramon's own words; each of the two steps (dry run, save) needs its own words.** Core: **main `6b96e0874aa0f2a36a526b11697a4294fccc3d78`** (merge of #350; contains #349 `caa487d8`, the one flag `OCR_IMAGE_ONLY_PDF = True` in `ddp_states/ia.py`). **Image: the hand-run needs NO image (a throwaway core worktree on `PYTHONPATH`); the NEXT scrapers image (v230) must carry core >= `caa487d8` so Iowa archive runs OCR new scans too.**
## What it is
Iowa has **34 error documents, all image-only ScanSnap scans (no text layer): 26 "Signed Enrolled Bill (PDF)" + 8 "Reprinted Marked Up" (governor's letter + scanned signed Act), 1,124 pages in all (2 to 84 pages each)** (Mac copy: 34 error rows, 0 other error rows; 0 non-error empty PDFs). `reextract ia` takes every error document of the state, reads the saved archive bytes (S3 on a local miss), and now OCRs the image-only ones (core's `ocr_pdf`, Tesseract, 300 dpi, 120 s limit per page; one failed page fails the whole document, which stays an error). Trial on the TEST VM (nothing saved): 24 sample pages read 1,352 to 1,735 characters a page and found "I hereby transmit" in all 8 letters; search-grade text (letterhead noise on page 1), like Colorado's. Plain-letter work, not bill text: each of these bills keeps 3 to 5 readable versions.
## Part 0 (read only, print first)
`tesseract --version` (first line; 5.x) and `tesseract --list-langs` contains `eng` in the hand-run container (the install is LOST at the next ddp-sync recreate: re-check it right before); `git rev-parse HEAD` of the worktree = `6b96e0874aa0f2a36a526b11697a4294fccc3d78` (or newer); `grep -n "OCR_IMAGE_ONLY_PDF" openstates/ddp_states/ia.py` shows True; `uptime` (no heavy load: OCR is CPU heavy on the shared 4 CPUs; `nice -n 19`).
## Step 1: the dry run
`os-text-extract reextract ia` (dry run is the default; `--session` optional). Prints `ia: [DRY RUN] N errored docs checked | now_fixed=X still_error=Y skipped=Z`.
**Expected: `34 errored docs checked | now_fixed=34 still_error=0 skipped=0`** (tolerance: now_fixed 30 or more, still_error up to 4: a page that exceeds 120 s under load fails its whole document: report the document id and retry once on a quiet host; checked 34 to 40). Time: 1,124 pages at 3 to 8 s a page = **about 55 minutes to 2.5 hours**; run it in one go from a quiet moment, not 02:00 to 05:00 UTC, no ddp-sync recreate meanwhile (it would remove Tesseract); stop it at a time Ramon names if he wants a hard stop.
## Step 2: the save (separate go)
Before it: a restore point and a saved copy of the 34 rows (ids, lengths, md5 of raw_text) as for the Michigan save; a fresh dry run must again print the same line; then `os-text-extract reextract ia --commit`. After it my Mac read-back: the 34 rows non-error with text (about 1,350 to 1,750 characters a page), other Iowa rows and other states unchanged, no bill `updated_at` moved.
## Stop rules
`skipped` above 0 (archive bytes missing: report the reasons), `still_error` above 4, any "tesseract timed out after 120 seconds" (name the document), any Traceback or "extraction raised", Tesseract missing, the core commit check failing, a host load alert.
## Not covered
Any other state, any scrape or restart, any change to the container beyond what Ramon approved earlier, LegBot (Iowa letters are not bill versions).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
