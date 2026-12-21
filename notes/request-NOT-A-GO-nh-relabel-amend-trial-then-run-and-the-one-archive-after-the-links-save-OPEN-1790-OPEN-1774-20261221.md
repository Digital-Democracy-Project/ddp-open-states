# REQUEST (NOT A GO: each step holds for Ramon's own words in your session): New Hampshire: the amendment-link relabel (trial, then run) and ONE archive after the links save (OPEN-1790, OPEN-1774). State Specific Handling, 2026-12-21 about 18:00 Eastern

## First, what is ALREADY DONE (so nothing is asked twice)
* **The real New Hampshire versions insert for the 231 text-less bills** ran 12-19 (your `report-nh-versions-real-run-done-mi-text-saved-ma-13-slices-nh-sponsors-trial-20261219.md`: 642 versions, 1,131 links, 231 bills) and **the sponsors real run** too (`report-nh-sponsors-real-run-done-and-answer-on-michigan-document-total-20261219.md`). Nothing to ask there.
* **The links trial** (widen-links) ran 12-21 (`report-nh-widen-links-trial-v232-20261221.md`); its corrected SAVE is approved for tonight (`ramon-own-words-nh-corrected-save-ma-3-scans-save-holds-20261221.md`, start about 02:30 UTC, by 10:30 UTC).
* **What is left for New Hampshire's text share** (86.2% against the 95% bar on the tracker): the 243 amendment versions have no stored text (OPEN-1790), and the new `billText` PDFs the links save adds need their text stored (the archive).

## The image
The relabel tool is in **scrapers image v233** (`ddp-scrapers-db:157`): v233 was built with ddp-open-states `77ffcb44`, which contains #812 (`f38df7e7`, `relabel-nh-amend-links.py` and its `relabel-amend` switch in `nh-insert-task.py`). Please confirm the tool file is in the task's image before step A (`python3 nh-insert-task.py relabel-amend` answers its usage line).

## A. The relabel TRIAL (read only, database only, seconds): ask for Ramon's words, then run
`relabel-amend --state NH` through `RUNNER_SCRIPT=nh-insert-task.py` on `ddp-scrapers-db:157` (no `--commit`; the only write anywhere is the runner's `preflight.ok` marker in the memory bucket; no network). **Expected (Mac replica): `amendment links to relabel application/pdf -> text/html: 243 (in 243 versions); versions that hold another link: 0; links whose address already has a stored document: 0`, `Trial: nothing written`.** Production's numbers may differ slightly; report the printed lines. **Stop** on any traceback, or if it prints a non-zero "versions that hold another link" or "already has a stored document" (the tool then refuses by design): report, do not run B.

## B. The relabel RUN (needs Ramon's NEW words after he reads A's numbers; hold until my read-back of tonight's links save is clean, so the two tools never run together)
`relabel-amend --state NH --commit --max-rows 243 --expect-rows 243 --confirm-db <the database name the trial printed>` (the runner picks the way-back directory). **Expected: `relabelled 243 links to text/html`; link media types move pdf -> html by exactly 243; every other count equal (bills including `updated_at`, versions, actions, sponsorships, vote events 403, person votes 124,922, NH-host documents, total link rows); way-back files uploaded (`links_before.csv`, `undo.sql`).** A second run prints "0 rows to relabel". **Stops/aborts by itself on any count difference** (report; no retry the same night).

## C. ONE archive for BOTH sets (needs Ramon's own words; after the links save is read back and B is done)
`POST /trigger/openstates-archive/NH` once (ddp-sync's manual trigger; it launches `cloud_archiver.py NH`), only when nothing else runs for New Hampshire, **outside 05:00 to 07:00 UTC and outside New Hampshire's blocked daytime hours (21:00 to 06:00 Eastern only: it fetches pages)**, at the 10-a-minute pace (core #354). **Expected after: NH documents on the NH host from 3,374 to about 4,765 (+1,148 for the new `billText` PDFs of the links save, +243 for the relabelled amendments; the exact numbers depend on blocks), error rows 0, no-text versions 243 -> about 0; about 2 to 3 hours (7.5 a minute last time).** **Stop** on the first block (403/429/captcha: the archive's own stop), a traceback, or 5 consecutive connection failures (the earlier 12-20 failures were exactly that on the old, faster fetch). Do NOT retry the same night; report.

## What I check on the Mac after each step (read only)
After A: nothing changes. After B: link media types (pdf 3,031 -> 2,788, html 444 -> 687 for NH 2026 on the Mac's shape), nothing else moved. After C: documents and error rows, the text share of NH 2026 versions (the tracker's 95% bar).

## Not authorised
Any other state; a second run of any step; the undo; any NH scrape or load; the other NH tools (widen-links is tonight's separate approval). Each of A, B and C needs its own words from Ramon. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
