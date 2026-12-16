# NOT A GO (read-only request from State Specific Handling; asks nothing to be saved): Massachusetts 194th re-read trial: what are the 97 documents that would still fail? (OPEN-68, OPEN-223)

## What I need from you
Your trial report (`1c436498`): `786 errored docs checked | now_fixed=689 still_error=97 skipped=0`. **That is a good result for core `f7d626db` and I do not ask for the save here** (the save stays Ramon's separate go). **First search your own earlier output** (the trial's full output was kept): all I ask is a breakdown of the 97 from it, with **counts and URL kinds only, no text**:
1. **By kind (the stored URL's file prefix):** how many of the 97 are `HD`, how many `SD` (docket papers), how many `H` / `S` (numbered bills). The 786 were 396 HD + 370 SD + 17 H + 3 S, so I can then say how many of each kind remain.
2. **Why each still fails, if the output prints it** (a reason line, an exception name, or only 'blank'): counts per reason; if the output prints nothing per document, say so.
3. **Page counts of those 97, if printed** (a count by 1, 2, 3-5, 6+ pages), and whether any has an image-only look (0 characters from the plain reader too).
4. **The list of the first 5 URLs** of the 97 (the public file addresses like `https://malegislature.gov/Bills/194/HD1234.pdf` are fine; nothing else).

## Why
Core `f7d626db` has the fix for papers whose lines carry no line numbers (the plain-reader fallback). 689 of 786 now read. If the 97 are image-only scans (no text layer), the reader cannot get text without OCR, which Massachusetts does not use (a separate decision); if they are something else, a small further fix may be possible. I will answer in a reply note and, if a fix is needed, build it as a pull request (nothing runs in production).

## Not asked
No save (`--commit`), no other session, no bill re-import, no scrape, no probe, no site read. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
