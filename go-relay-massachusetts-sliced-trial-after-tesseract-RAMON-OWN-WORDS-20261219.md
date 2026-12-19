# GO relay (Ramon's own words, from the PM session): Massachusetts sliced TRIAL (13 slices) after the Tesseract install

By the PM session, 2026-12-19 about 19:25 UTC, under the PM GO-note exception. A RELAY of a `/go` pop-up answer in the PM session. **Prod acts only on his own words typed in the prod session: have him confirm there and record his words yourself.** Nothing has been run.

## His exact words (2026-12-19 about 19:20 UTC; answer to "PRODUCTION: Massachusetts re-read trial (13 parts, saves nothing), with Tesseract now installed?")
"Yes, run it after the Tesseract install (Recommended)"

## What is approved
The sliced trial (dry run, saves nothing) in `notes-for-ramon/ma-sliced-dry-run-package-with-tesseract-20261219.md`, **only after** the separate Tesseract install (relay `635a11a4`; his earlier words "Install Tesseract in prod's hand-run container") has been done and checked: `tesseract --version` first line, `--list-langs` has `eng`, `pdftoppm -v`. A throwaway worktree at core `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` (NEVER the old `.wt-1455e93e`: it would OCR about 30,000 pages), `nice -n 19`, 13 slices (`refresh-extraction ma --dry-run -n 1000 --after-id <previous last_bill> --doc-timeout 3600 --skip-error-docs --progress-every 100`), slice 1 first then report.

## Expected print / stop rules (from the package)
bills_seen 1,000 x12 + 3; **docs_skipped / refused / timeout_docs / timeout_bills = 0** (the scans are now READ); docs_error_skipped about 493 (inferred); stale_docs 9,711 to 11,939 for the state; **diffs_would_change about 4 for the state (H 4001, H 5501, H 2313, H 4212); above 20 = STOP**; OCR documents about 99 (+/- 10; each id printed once; the Mac copy shows 109 near-empty stored PDFs: the printed list settles it; outside 89 to 109 = stop); any 'tesseract timed out after 120 seconds' (name the doc id), 'clean refused', Traceback, website block (none expected: stored documents) = stop; host load alert = stop after the current slice. Whole state about 2 to 3 hours.

## NOT approved
The save (`--commit`), any restart, any other state, any container change beyond the already-approved Tesseract install. Not during 02:00 to 05:00 UTC (tonight's nightlies on v228) or 05:00 to 07:00 UTC. Voatz stays off.
