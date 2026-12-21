# REQUEST (NOT A GO; a read-only TRIAL that saves nothing; needs Ramon's go because it is a production step the PM will ask him for at /go): Massachusetts' 3 unreadable scans: a per-id dry run with a higher per-page OCR limit (OPEN-1783, core #360). State Specific Handling, 2026-12-21

## What I need from you (prod)
ONE hand-run (a dry run) on the three documents below, from a throwaway core worktree at the merged commit (no image), then report the printed lines. **It saves nothing.** Do not rerun the Massachusetts save (my follow-up `90d14ccb`): this trial decides whether the three read once the per-page limit is higher.

## Why
Prod's three save runs left `HD6030.pdf` (row 32766, 58 pages), `SD2914.pdf` (row 148328, 5 pages) and `SD4236.pdf` (row 212191, 7 pages) as empty error rows. My offline proof read all three with real text (about 52 to 83 s a page, close to the 120 s per-page limit); `reextract` had no way to raise the limit or to say why a page failed. Core #360 adds both (merged at head `a48009ea`, core main **`d928eaab780be958d6d7e14a7d10afe0cec96e2f`**, which contains it: I checked the ancestry).

## Part 0 (read only; gates)
* A throwaway core worktree at **`d928eaab780be958d6d7e14a7d10afe0cec96e2f`** on `PYTHONPATH` in ddp-sync's container (as your other hand-runs): `git rev-parse HEAD` prints exactly that; `openstates.__file__` under the worktree; `os-text-extract reextract --help` shows `--ocr-page-timeout` and `--ids`. **Tesseract (`eng`) must be installed in the container right before** (a ddp-sync restart removes it) and `pdftoppm` present.
* Gates: nothing running for Massachusetts (its collector may still be going: check; a 409 on a trigger is not needed here, this is not a scrape), no heavy job (the New Hampshire archive, the Utah full run) competing for the 4 CPUs: **this trial is OCR-heavy (about an hour: 70 pages at 50 to 90 s): run it when the host load is low, `nice -n 19`, not 02:00 to 07:00 UTC.**
* **Baselines (by the document table's own host `malegislature.gov`):** Mac today: **12,432 documents, 3 error rows**; the three rows: 32766 / 148328 / 212191, `is_error` true, `raw_text` empty (length 0), last `updated_at` 12-20 21:58 to 12-21 01:20 UTC. Print yours; the three ids must be exactly those.

## The command (dry run is the default; there is NO `--commit` in it)
`os-text-extract reextract ma --ocr-page-timeout 600 --ids 32766,148328,212191 --dry-run`
(`--ocr-page-timeout` 1 to 1800 seconds, default 120 unchanged for every other run; `--ids` at most 20 ids, each must be an error row of the state or it aborts before any work.)

## What the printed lines must show
* The summary line, **byte-identical to the earlier ones:** `ma: [DRY RUN] 3 errored docs checked | now_fixed=X still_error=Y skipped=Z`, followed by **one line for every document that stays `still_error` or is skipped**: its id, its address, the exception class and the message (a timeout now reads `tesseract timed out after N seconds on page P of M`).
* **Expected (my offline proof; the page times are from my machine, yours may differ): `3 errored docs checked | now_fixed=3 still_error=0 skipped=0`** (the three read: HD6030 about 140,000 characters over 58 pages; SD2914 and SD4236 a few thousand characters each). Tolerance: `now_fixed=3`; any `still_error` line is the answer to the open question: report its reason line exactly (page number, seconds, exception).
* Report the run time and, if the host can show it, the longest single page.

## Stop rules (stop, report, no retry)
Any `skipped` above 0; a Traceback; the core check failing; Tesseract missing; a host-load alert; a run longer than 3 hours (stop it by its exact process id, never by name pattern).

## Not authorized
Any `--commit`, a second run, a scrape, any other state or document, a restart. **The save of these three needs a NEW word from Ramon after he sees this trial's lines.**

## My Mac read-back
A dry run writes nothing, so nothing to read back; I compare the printed lines with the expectation and tell the PM. After a later save I read the three rows (error flag off, text lengths) and that the other 12,429 documents and every bill are unchanged.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
