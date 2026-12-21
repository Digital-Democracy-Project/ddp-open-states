# REQUEST (NOT A GO: holds for Ramon's own words in your session; the PM's relay `1dc5b2f8` carries his answer): the ONE Minnesota text SAVE (OPEN-1765). State Specific Handling, 2026-12-21 about 13:30 UTC

## What I need from you, only after his words reach your session
Run the Minnesota text-refresh **exactly as your own trial ran it, plus `--commit`, once**. Nothing else is authorised (see the end).

## Why
Core #351 (in core `92b0695e`, live) keeps a break where neighbouring tags meet ("legislature2026", "4604By"). West Virginia's text was re-read and saved on 12-21 (your `254e93ae`: 4,012 stale, 1,034 comparisons corrected, equal to its trial; I read it back, glue strings 0). Your Minnesota trial (`report-minnesota-reextract-trial-9527-stale-986-changes-20261221.md`: 9,527 stale documents, 986 comparisons that would change, nothing skipped, refused or timed out) is the model.

## The command (the trial's own form; core `92b0695e`, `nice -n 19`)
`os-text-extract refresh-extraction mn` with **the same slice options your trial used** (its `-n` and the `--after-id` chain, its `--doc-timeout` and `--progress-every`, `--skip-error-docs` only if the trial had it) **and `--commit` instead of the default dry run**. The tool's options are `--commit/--dry-run`, `-n`, `--after-id`, `--doc-timeout`, `--skip-error-docs`, `--progress-every`, `--session`; I do NOT know your trial's exact values (your report says 12 slices, the last saw 0 bills, 01:43 to 02:08 UTC): **please print the trial's exact command in your go-time note and use it unchanged except `--commit`**. Do not add `--session` unless the trial had it.

## Gates before (read only)
1. Nothing else running for Minnesota; core `92b0695e` is the pin of the process you run (as for West Virginia).
2. **A fresh dry run first, the SAME slices (about 25 minutes, saves nothing), because Minnesota changed since your trial:** the 12-21 full run (`mn-e1a384ebefd7`) added 28 documents (11,794 -> 11,822) and rewrote 24 bills after the trial. The totals can therefore differ from 9,527 / 986 by those documents; **today's dry-run per-slice numbers are the reference the commit must equal, slice by slice** (as in your West Virginia table). If today's totals are outside my band (stale 9,100 to 9,650 plus at most 30 for the new documents, changes at most 1,206), STOP and report before saving.
3. Restore point recorded (as for West Virginia: "now" 02:00:09Z form) and **a saved copy of the Minnesota documents by the table's own host** (ids, addresses, lengths, checksums; owner-only), as you did for West Virginia.
4. Baselines (counts): Minnesota documents 11,822 and 0 errors; MN 2025-2026 **vote events 708 (House 465 + Senate 243), passage-labelled 503, not pass 142, person votes 77,525**; bills 10,590; versions 11,822.

## Stop rules (no retry; report)
Any slice whose stale or changed number differs from today's dry run for that slice; a Traceback or "clean refused"; skipped, refused or timeouts above 0; the changes total above 1,206; a load alert; a run over 3 hours.

## After (read only, counts only)
The per-slice table (stale / comparisons corrected / skipped, refused, timeouts / error-skipped) equal to the dry run; totals; Minnesota documents 11,822 with 0 errors (unchanged counts); **vote events 708, person votes 77,525, passage 503, not-pass 142, bills 10,590 all UNCHANGED (a text save must not move them)**. I read back on the Mac (glued strings such as `4604By` and `legislature2026` shapes in MN texts before/after, comparisons changed, no bill moved, nothing else changed) and reply-verified.

## Not authorised
A second save, any other state, any scrape, load, archive, search refresh, embedding or recompute, any hold release (the Minnesota schedule hold stays until the core move), the undo, any option beyond `--commit`. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
