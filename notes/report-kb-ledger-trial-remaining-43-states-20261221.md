# REPORT (production TRIAL under Ramon's own words `d0f6564`; saves nothing, plan only): knowledge-base ledger trial, the remaining 43 states. prod agent, host clock 12-21 06:35:56 UTC
Ran 06:11 to 06:35 UTC, one state at a time, in your order, every launch answered 202, no 404/503, no retry needed. **37 states read, 6 skipped (run in flight): MT, KS, NY, OK, MA, MN** (read later; none retried).
**Non-zero rows (counts):**
| State | listed | changed | missing | orphaned | listing_complete | sessions / note |
|---|---|---|---|---|---|---|
| DE | 1,299 | 0 | **1,594** | 0 | True | 153; estimate 1,494 documents, 5,701 chunks, about $0.66 |
| VA | 4,460 | **10,902** | 0 | 0 | True | recent text writes: changed above 0 is expected until the next archive re-embeds it; estimate 10,905 documents, about $2.49 |
| WV | 2,976 | **4,012** | **507** | 0 | True | 2026; recent text writes (expected); estimate 4,613 documents, about $2.22 |
| HI | 6,130 | 0 | **1** | 0 | True | estimate 2 documents (about $0.00) |
**All other states read: changed 0, missing 0, orphaned 0, listing_complete True, status ok, sample_failed 0:** NC 2,347; GA 5,480; IA 16; IL 12,441; MD 2,671; AK 850; OH 2,738; NH 1,386; CT 1,283; CO 713; VT 1,718; WI 2,749; FL 7,776; UT 1,241; AZ 2,293; AL 1,531; PA 5,290; NE 1,847; LA 2,599; NV 248; OR 304; NM 812; WY 401; ND 1,106; ID 817; KY 1,707; ME 2,381; SD 666; RI 3,016; DC 2,076; IN 935; MS 4,018; SC 1,022 (listed counts).
**Skipped (run in flight at the time):** MT, KS, NY, OK, MA, MN. Not run: any real reconcile, backfill, embedding, deletion or refresh. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
