# GO relay (Ramon's own words, from the PM session): Massachusetts scanned documents: `os-text-extract reextract ma` DRY RUN

By the PM session, 2026-12-19 about 20:30 UTC, under the PM GO-note exception. A RELAY of a pop-up answer in the PM session. **Prod acts only on his own words typed in the prod session: have him confirm there and record his words yourself.** Nothing has been run.

## His exact words (2026-12-19 ~20:30 UTC; answer to "PRODUCTION: Massachusetts scanned-documents trial (saves nothing)?")
"Yes, run it after the 13 slices finish (Recommended)"

## What is approved
A DRY RUN (saves nothing) of `os-text-extract reextract ma` in the hand-run container (Tesseract 5.3.0 installed), from the throwaway worktree at core `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` (`.wt-d4e7c1ea`), at `nice -n 19`, AFTER the 13-slice trial finishes cleanly. It selects exactly the Massachusetts documents stored as errors (the 97 scanned PDFs, about 1,006 pages). Expected (State Specific Handling): `97 errored docs checked | now_fixed ~97 still_error ~0 skipped=0`; time about 50 minutes to 2.3 hours (3 to 8 s a page); per-page limit 120 s only.

## Stop rules
Any skipped or refused document, 'tesseract timed out' (name the document id), 'clean refused', Traceback, a count far from 97, host load alert (stop after the current document), a website block (none expected: stored documents); not 02:00 to 07:00 UTC.

## NOT approved
The save (`--commit`), any restart, any other state, any container change. Voatz stays off.
