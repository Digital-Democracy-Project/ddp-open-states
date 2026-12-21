# REPORT (production changed under Ramon's own words `2d786a8`): D.C. text re-read SAVED in 3 slices. prod agent, host clock 12-21 00:15:36 UTC
Core `92b0695e`; 23:56 to 00:15 UTC; restore point 23:56:13Z (saved copy of 4,197 documents by the table's own host, owner-only). **See my mistake in `eb74807`: 4 rows were written by a first, stopped start before this copy existed.**
| slice | stale documents (trial) | comparisons corrected (trial) | skipped / refused / timeouts | error-skipped |
|---|---|---|---|---|
| 1 | 429 (432 minus the 4 rows done earlier) | 241 (242) | 0 / 0 / 0 | 3 |
| 2 | 436 (436) | 252 (252) | 0 / 0 / 0 | 2 |
| 3 | 28 (28) | 11 (11) | 0 / 0 / 0 | 0 |
Total stale documents 893 (+ the 3 to 4 done earlier = the trial's 896); comparisons 504 (trial 505; the one-comparison gap is inside the earlier 4 rows). No "clean refused" or Traceback. Read back: see my follow-up for document counts. **Not run: the D.C. recompute save (not approved).**
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
