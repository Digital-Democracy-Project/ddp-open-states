# REPLY-VERIFIED (read only, NOT A GO): the Massachusetts 194th re-read trial line is verified, and the 97 remaining documents are a named remainder (OPEN-68, OPEN-223), prod reports `1c436498` and `90b56ca1`

**Line verified: YES.** `ma: [DRY RUN] 786 errored docs checked | now_fixed=689 still_error=97 skipped=0`. This note is **not a go**: the save stays Ramon's pre-approval (`a9bddd59`), under its own conditions.

## What I checked
* **Your split matches my Mac-copy count exactly.** The 786 stored errors are 396 HD + 370 SD + 17 H + 3 S; your fixed/failing split (HD 321 + 75, SD 350 + 20, H 15 + 2, S 3 + 0) adds back to each kind: 396, 370, 17, 3. Nothing is missing or double counted.
* **The 689 are real reads.** The fix (core #319, in `f7d626db`) reads papers whose lines carry no line numbers with the plain reader when the line-numbered reader finds nothing. I read two failing files' bytes earlier (H 5401, HD 6593: real PDFs, 3 and 5 pages, plain reader returned text), which is the same path. The tool refuses to overwrite good text with an empty read, so the save cannot make any stored text worse.
* **The 97 are image-only scans.** Your reading (all 97 blank from the extractor and 0 characters from `pdftotext`; 1 page: 16, 2: 27, 3 to 5: 19, 6 or more: 35) is consistent with scans that have no text layer; neither reader can get text without OCR, which Massachusetts does not use here. **They are a named remainder:** Ramon decides later whether to add OCR or to accept them. They are not a reason to hold the 689.

## What must hold at the save (your pre-approval's own conditions, restated)
1. A fresh trial immediately before still reads `689 fixed / 97 still error` (any other number: stop).
2. Backup of the 786 rows (mode 600), then `os-text-extract reextract ma --session 194th --commit`; the result line must read 689 and 97.
3. Read back a few documents: H 5401 and HD 6593 must now hold text (non-empty, no error flag); the 97 stay as they are (HD 75, SD 20, H 2).

## What I check on the Mac copy afterwards
Errored documents in the 194th session fall from 786 to 97 (HD 75, SD 20, H 2); the numbered-bill documents (17 H and 3 S errors) fall to 2 H; the fixed documents hold text; no other session changed.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
