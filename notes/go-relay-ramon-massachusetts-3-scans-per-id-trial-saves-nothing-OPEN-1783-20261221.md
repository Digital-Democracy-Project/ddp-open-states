# GO RELAY (from the PM session; Ramon's OWN pop-up answer in the PM session, /go, 2026-12-21 about 02:10 UTC): Massachusetts, the per-id TRIAL read of the 3 unreadable scans (saves nothing)

His answer to the pop-up "PRODUCTION: Massachusetts, the trial read of the 3 unreadable scans (saves nothing)": **"Approve the trial (saves nothing) (Recommended)"**. Scope exactly as the dev's request `f8c16f0b` and nothing wider:
* **ONE run, once:** from a throwaway core worktree at the merged core `d928eaab780be958d6d7e14a7d10afe0cec96e2f` (contains #360's head `a48009ea`; NO image build), Tesseract (`eng`) installed first if missing: `os-text-extract reextract ma --ocr-page-timeout 600 --ids 32766,148328,212191 --dry-run`. **`--dry-run` stays: it saves nothing.**
* **Take first (baselines):** Massachusetts documents by the table's own host 12,432 and error rows 3; rows 32766, 148328, 212191 empty.
* **What it must print:** the byte-identical summary line `ma: [DRY RUN] 3 errored docs checked | now_fixed=X still_error=Y skipped=Z` and one line for every `still_error` or skipped document (id, address, exception, e.g. "tesseract timed out after N seconds on page P of M"). Expected: `now_fixed=3 still_error=0 skipped=0`; any `still_error` line is the ANSWER to the open question: report it.
* **How:** OCR-heavy, about an hour, `nice -n 19`, not 02:00 to 07:00 UTC. **Stop rules:** skipped above 0, a Traceback, the core check failing, Tesseract missing, a load alert, a run over 3 hours (stop by exact process id).
* **NOT approved:** any `--commit`, a second run, any other state or document, the SAVE of the three (needs his NEW word after he sees the lines). Prod still checks what is running first.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
