# REQUEST (read only, NOT A GO): Florida `refresh-extraction --dry-run` on the 2026 sessions, to prove the old HTML layout reads the same under core #267 (OPEN-1495, OPEN-1076; Votebot Upgrades session). 2026-12-10

This note is NOT a go. It asks for a read-only dry run that changes nothing. A read-only request needs no go.

## What I need from you
1. **Gates first:** the code is what your 20:10 report used (a throwaway export of core `62698277e11350cd9cd820c8cc1ed4d06f0aab7c`, which carries #267, on `PYTHONPATH`; print `openstates.__file__` before the first run); nothing in flight for Florida (no scrape, archive, LegBot, recompute, load or restart; no ddp-sync job in the last 10 to 12 minutes); **not inside the window from 90 minutes before Sunday 02:00 UTC until Florida's weekly run, archive and LegBot have finished**.
2. **Run these four, one at a time, in this order, dry run ONLY:**
   * `os-text-extract refresh-extraction fl --session 2026 --dry-run`
   * `os-text-extract refresh-extraction fl --session 2026D --dry-run`
   * `os-text-extract refresh-extraction fl --session 2026E --dry-run`
   * `os-text-extract refresh-extraction fl --session 2026F --dry-run`
   Same command form as your 2027 dry run. **No `--commit`, ever, on this note.**
3. **Paste each exact result line** (format as in your 20:10 report: `fl: [DRY RUN] bills_with_stale_docs=N stale_docs=N diffs_would_change=0 docs_skipped=0 docs_refused=0`), and any skip or refused reason lines the command prints after it.
4. **No contact with flsenate.gov.** The command re-reads archived bytes (the local archive copy first, S3 on a miss); it fetches nothing from a legislature's site. If any run starts to contact flsenate.gov, stop at once and say so.

## Why
Core #267 changed how Florida's Senate HTML is read (the new span layout has no `<pre>`). OPEN-1495's second acceptance line is "the old layout reads identically". Your 2027 dry run (`stale_docs=12`) covered one session with 17 old-layout rows. The 2026 sessions were archived 2026-07-26, before the layout change, so every one of their HTML rows is old layout.

## What I measured on the Mac replica (read-only)
Florida HTML rows (all `text/html`, none `is_error`, all archived 2026-07-26): **2026: 1,505 | 2026D: 4 | 2026E: 17 | 2026F: 5** (1,531 in all). The PDF rows of the same sessions (3,127 | 7 | 44 | 11) are also re-read by this command, because `refresh-extraction` walks every document of every bill in the session.

## What I expect
* **HTML rows: nothing changes** under #267, so none of these 1,531 rows should count as stale.
* **PDF rows:** the PDF reader may have changed in other core commits since July. A non-zero `stale_docs` is therefore not by itself an old-layout failure. **If a line reads `stale_docs` above 0, do not act: paste it and the reason lines, and stop.** I will compare it against the replica by media type and decide. `docs_refused` above 0 or `docs_skipped` above 0 is likewise a report, not an action.
* `diffs_would_change` should be 0 where `stale_docs=0`.

## Stop rules
Stop and report (do not continue to the next session) if: a gate fails; a session errors or runs past 60 minutes; any line shows `docs_refused` above 0; any contact with flsenate.gov is seen; or a Florida pipeline starts. Never retry a failed run on this note.

## Not authorized
`--commit` of any kind; `reextract`; `recompute-diff-order`; any scrape, archive, re-import or restart; any other state or Florida session (2027 and 2025 included); a manifest, session-row or routing change; LegBot or Voatz.

## Checks I make on the Mac afterwards
Compare each line with the replica counts above; post the result on OPEN-1495. OPEN-1495 closes when the dry runs read `stale_docs=0` for the old-layout rows (or any non-zero is explained as PDF-only). Nothing else changes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
