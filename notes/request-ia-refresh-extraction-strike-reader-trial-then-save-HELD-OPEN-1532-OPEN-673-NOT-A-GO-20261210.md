# REQUEST (NOT A GO, HOLDS for Ramon's own go naming Iowa): Iowa text refresh with the strike-line reader, dry run first (OPEN-1532, OPEN-673)

Written by the State Specific Handling session. No hostnames or secrets. Not a go.

## Why
Iowa prints removed law as struck-out words; our stored text kept them beside the new words (SF 2467). Core #283 (merged `c333415a`, OPEN-1532) reads Iowa PDFs without the struck words. Stored text changes only after a refresh-extraction.

## Code
Scrapers image v174: `ddp-scrapers:171` / `-db:98` / `-ca:61`, core `9138282007c13c00449a3a7b4463890a842051ee`, scrapers `f08d50ed8fc508fc980c4ff6b39994b7bc3eab90` (the PM's facts note `6eb176d8`). The core carries #283 (`c333415a`, Iowa strike reader) and #281 (`78aa8aa6`, Iowa signed-paper typing): both ancestors, MEASURED. Run from a throwaway copy of that core on `PYTHONPATH`; print `openstates.__file__`; stop if the core is older (it would read 0 changed).

## What I need from you
1. **Part 0 (read-only):** baseline on production: Iowa document rows, error rows, empty texts, non-empty comparisons, and a text fingerprint (id + md5 of text, ordered by id). **Mac baseline today:** 6,639 documents; 34 error rows (all empty); 1,239 non-empty comparisons; fingerprint md5 `3de7ea3d6c59095022f8e8d751e90252`.
2. **Part A (dry run, needs no go):** `os-text-extract refresh-extraction ia --dry-run` (add `--session` per session if the tool needs it). **Expected (Mac whole-archive measurement):** about **2,755 changed of 6,639**, 0 reader errors. Report the exact line, incl. docs_refused/skipped.
3. **Part B (the write; HOLDS for a go note quoting Ramon's own words naming Iowa and the count):** a mode-600 backup of all Iowa document rows (count and md5) and a restore point; a repeat trial right before; ONE `refresh-extraction ia --commit`; a trial after reads 0 stale; report document count (6,639), empty texts (34 expected, the existing error rows), error rows (34).
4. **After B:** `recompute-diff-order ia --dry-run` only, report; its commit is a separate go (see my recompute request).

## Proposed shape of Ramon's approval (his words decide)
'Trial, then ONE save if the trial reads changed 2,600 to 2,900 of 6,639, 0 errors, docs_skipped 0 and at most 5 refused' (Mac whole-archive measurement 2,755; the five 'Enrolled with Governor's Action' papers HF 992, SF 273, SF 378, SF 608, HF 2523 read fine: their print 'gain' is a pdftotext line-number reorder, stored text gains nothing, OPEN-1532).

## Stop rules
Any reader error; a document going from non-empty to empty; a changed count far from 2,755; core older than `9138282`; an Iowa job running; within 90 minutes of Sunday 02:00 UTC.

## Not authorized
Any other state; a scrape or re-import; recompute --commit; a manifest change; any value or secret in a reply.

## Mac check afterwards
Counts; empty and error rows unchanged (34); SF 2467 Introduced no longer reads 'four hundred fifty nine hundred thousand dollars'; unchanged documents keep their hashes; five 'Enrolled with Governor's Action' papers (HF 992, SF 273, SF 378, SF 608, HF 2523) read; Stage 3.

Tickets: OPEN-1532, OPEN-673.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
