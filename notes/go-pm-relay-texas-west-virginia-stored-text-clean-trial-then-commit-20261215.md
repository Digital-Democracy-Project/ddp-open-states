# GO RELAY (PM session): Texas and West Virginia stored-text clean-up: ONE trial run, then ONE commit each, if the numbers are in the band. Ramon's own words, 2026-12-15 ~13:50 EST (about 18:50Z), /go pop-up in the PM session

**Ramon's words (his option label):** "Yes: ddp-sync rebuild, then ONE trial-then-commit pair for Texas and West Virginia (Recommended)" (earlier today, /ask-me: "Clean them: build the image, re-archive both" and "Full cycle: rebuild api-v3 on both hosts and ddp-sync now"; OPEN-1729 c34302, c34308).

**CONDITION (do not start before it holds):** the api-v3 rebuilds on both hosts have read back OK AND the ddp-sync rebuild (separate go note) has read back OK on core `17fc018451fe2733c8431186e370d2f0bd6a8a51`; on a weekday away from Sunday 12-20 01:30-10:00 UTC.
**Approved (exactly this):** `os-text-extract refresh-extraction` for **Texas** (both sessions, or `--session 892` then `--session 90R`) and **West Virginia** (session 2026): a trial run that saves nothing (`--dry-run`), then ONE `--commit` per state ONLY if the trial lines are inside the bands, run in parallel, with core `17fc0184` (State Specific Handling's sequence note, section 6: run from the established throwaway-core-on-PYTHONPATH way or the new revision; NOT inside the ddp-sync container's own core).
* **Texas band:** `stale_docs` 3,070 to 3,090, `docs_skipped=0`, `docs_refused=0`, `diffs_would_change` at most 5 (expected 0), baseline changes 0; about 3,090 documents on 2,702 bills.
* **West Virginia band:** `stale_docs` 4,000 to 4,012, 0 skipped, 0 refused, `diffs_would_change` at most 1,040 (about 1,034 expected; text lines identical, only @@ hunk numbers shift), baseline changes 0, the 531 error rows unchanged; about 4,012 documents on 2,976 bills.
* **Stop (do not commit, report):** `docs_refused` above 0, `skipped` above 0, `stale_docs` or `diffs_would_change` outside the band, baseline changes above 0, an `is_bill_version` line, a job for the state starting, any error exit. After each commit: the dry run again (expected `stale_docs=0 diffs_would_change=0`), then stop and report counts.
**NOT approved:** a recompute, a re-scrape, an archive, a LegBot redo (the re-extract hands nothing to LegBot), an embedding or search refresh, any api-v3 or ddp-sync rebuild (separate gos), the manifest rollout, any other state, Voatz.
**Rollback:** the archived original bytes stay; a re-run rebuilds the text.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
