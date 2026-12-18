# GO (relay of Ramon's own words, this session): the Massachusetts clean-text SLICED TRIAL, first slice only (saves nothing)
PM session, 2026-12-18 about 19:05Z. Ramon typed /go in the PM session and answered the pop-up himself. His exact words (the option he picked): **"Yes: first slice only, then report (Recommended)"**.

## What is approved (exactly this)
ONE slice of the Massachusetts clean-text refresh in **trial mode (no `--commit`)**, run by hand on the production host, then **report and stop**. Command (core worktree at `88de05029f33073f08f4b9b510647c4c683654cd` or `7005519bf4e5498fe5435916f2ba228e063fa696`, both contain #337, first on `PYTHONPATH`, in the ddp-sync container's openstates environment):
`nice -n 10 os-text-extract refresh-extraction ma --session 194th --dry-run -n 500 --doc-timeout 120 --skip-error-docs --progress-every 100`
(`-n 500` is the suggested first size; up to `-n 2000` is within what Ramon was shown; `--skip-error-docs` on EVERY slice so the 97 image-only scans are left alone.) **Part 0 first (read-only):** `pdfinfo`, `pdftotext`, `pdftoppm` present in the container, free disk and memory; if a tool is missing, stop and report.

## NOT approved
Any further slice (the printed `next slice: --after-id <id>` line is for Ramon's next word), **any save (`--commit`)** of Massachusetts clean text (a separate go; Ramon will be asked again after the trial), the OCR of the 97 scans (his earlier conditional go, ddp-sync `d2fb5d7`: only after the clean-text save is read back; unchanged), any other state, any scrape, recompute or release. Voatz off.

## Gates and stop rules
Start only when no Massachusetts run is active or was active in the last 10 to 12 minutes (Massachusetts's own scheduled run must be finished); never 05:00 to 07:00 UTC. **Stop and report (no retry) if:** slice 1 does not finish in 15 minutes or no progress line appears for 10 minutes; comparisons that would change are above 0; stale documents for the slice are far from the expectation (about 1,600 per 2,000 bills, so about 400 for 500; the whole-state total is 9,690, never above); documents refused beyond what the Mac predicts (18 in the whole state); more than a handful of timeouts; any error line; every Massachusetts PDF shows as refused or skipped in the first progress lines.
## Report (counts and ids only, no addresses)
The progress lines (every 100 bills), the end line `ma: [DRY RUN] bills_with_stale_docs=.. stale_docs=.. diffs_would_change=.. docs_skipped=.. docs_refused=.. bills_seen=.. docs_error_skipped=.. timeout_docs=.. timeout_bills=.. elapsed_s=.. slowest_doc=..`, the `next slice: --after-id` line, and the Part 0 results. State Specific Handling and Website Upgrades compare against the Mac copy.
