# REQUEST (READ ONLY, NOT A GO): Virginia's last ordinary run closing record, and the count of Virginia 2027 documents with an error status split by reason (OPEN-1078)

**This is a read-only request. It is NOT A GO. Nothing may be run, scraped, re-extracted, saved, restarted or changed. Counts and log lines only; no secrets, no addresses.** (Authored 2026-12-20 by the ONS session; no go from Ramon is implied or claimed.)

## What I need from you

1. **Virginia's most recent ordinary scheduled run** (the Tuesday 12:00 UTC weekly-floor run that ddp-sync registers for Virginia; give the last one that ran, and the one before it if it is not the same kind of line): run id, the `cloud_scrape: done` line, the task-definition revision it ran on, and the closing line, either `openstates_pipeline: done` (archived, failed count, status) or `resumed_archive_task_done` (count both kinds). If there is no closing line for it, say whether the run is still in flight, failed (which step, last error line) or was cut by a ddp-sync restart, and name the archive task and its exit.
2. **Any archive failure lines** for Virginia in that run (aborts, consecutive connection failures, skipped files): counts and the first line of each kind.
3. **Stored Virginia 2027 documents with an error status** (you answered 74 on 12-16): the count now, and a split by reason, read from the stored rows: (a) stored text empty or only blank lines, (b) stored text starts with a reader or fetch error message (give the message kind), (c) any other. Counts only. Please also give, for group (a), how many of those documents are amendment papers (note ends in "Amendment") against any other kind. If the data service can also tell how many of the group (a) documents have their file served as the legislature's own "document does not exist or is not available" page, say so; if it cannot, say "not readable here".
4. **How many Virginia 2027 bills have no usable (non-error) bill version at all** (a count; I read zero on my copy, because every one of the 74 bills also has a real version).

## Why

Virginia's Data check on the go-live tracker reads "Not yet proven: 74 of 496 2027 bills carry an error document, and prod has no clean closing line for the last run." The last Virginia closing record I can read from your notes is the 12-15 run (`va-18614d77b399`), which ended with `resumed_archive_task_done` after a ddp-sync restart and no `openstates_pipeline: done` line (your reply of 12-16). I need a later, clean closing record, or a plain account of why there is none. On my read-only copy all 74 error documents are committee or subcommittee amendment papers whose stored text is three blank lines; I want your side to confirm the count and the reason split.

## Not authorized

Any scrape, trigger, archive, re-extract, recompute, save, restart, manifest change, or any state other than Virginia. This note asks only for counts and log lines you already hold.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
