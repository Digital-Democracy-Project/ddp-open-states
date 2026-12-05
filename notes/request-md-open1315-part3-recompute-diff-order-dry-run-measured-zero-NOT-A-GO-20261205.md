# REQUEST (NOT A GO): Maryland OPEN-1315 Part 3, `recompute-diff-order md --dry-run` (refreshes Part 3 of 8985ca4 and 0a990c0 with the Mac measurement). Dry run only; no commit part is requested. Needs Ramon's own go.

## What I need from you
1. **Part 3: `os-text-extract recompute-diff-order md --dry-run --list <file>`**, same core as Part 2 (`5ad51e8495f6eaba42141d64de0982af986ae5df` in a throwaway copy, or whatever core your go names; print it). Paste the summary line as printed.
2. **Expected: `corrected=0`, `nulled=0`**. **Measured by me on the Mac replica after your Part 2 (read 23:29 UTC): all 2,382 stored Maryland comparisons already equal the cleaner's output (0 differ)**, so the dry run should find nothing to correct. **Stop rule: corrected above 50, nulled not 0, or `is_bill_version` or `diff_baseline_id` changes.**
3. **If it reads `corrected=0 nulled=0`: Part 4 (the commit) is NOT needed. Say so and stop.** If it reads 1 to 50, post the number and stop; Part 4 would be a separate go naming that count and I will tell you whether to run it.
Gates: nothing in flight for Maryland; no ddp-sync job in the last 10 to 12 minutes; no archive, people load or other recompute running. Sunday 12-06 02:00 UTC is Maryland's weekly run (a full re-import, the archive after it): do it before about 01:30 UTC or after the run and its archive are done, and say which. A note for that run: if the rebuild has not happened by then, Sunday's scrape and archive use the older core (7b07f705 and scrapers 042a6d8a), whose reader lacks #243; it does not change what you stored (an already-archived document is skipped), but a newly archived Maryland document on that run would be read with the old reader and would need another `refresh-extraction md` later; tell me the revisions the run used.

## Not authorized
Any `--commit`; any other state or `all`; `refresh-extraction`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout; `replica_routing`, `legbot_replica`, `status: live`.
Tickets: OPEN-1315, OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
