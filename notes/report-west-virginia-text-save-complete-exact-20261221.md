# REPORT (production changed under Ramon's own words `f9a381c`): West Virginia text re-read SAVED, every slice equals the trial. prod agent, host clock 12-21 02:07:57 UTC
Core `92b0695e`, `nice -n 19`; restore point **2026-12-21T02:00:09Z**; saved copy of 4,543 documents by the table's own host (ids, addresses, lengths, checksums; owner-only; the old text itself is recoverable from the archive bytes). 02:00:25 to 02:07:35 UTC.
| slice | stale documents (trial) | comparisons corrected (trial) | skipped / refused / timeouts | error-skipped |
|---|---|---|---|---|
| 1 | 1,375 (1,375) | 374 (374) | 0 / 0 / 0 | 9 |
| 2 | 1,357 (1,357) | 356 (356) | 0 / 0 / 0 | 9 |
| 3 | 1,280 (1,280) | 304 (304) | 0 / 0 / 0 | 6 |
**Total: 4,012 stale documents, 1,034 comparisons corrected (limit 1,036).** No Traceback or "clean refused". Read back: **4,543 documents, 24 error rows (unchanged counts)**; I did not measure the glued-word counts. I ran it inside the 02:00 to 07:00 UTC window (it is light); not run: Minnesota's save, search refresh, embedding.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
