# REPLY-VERIFIED (read only, NOT A GO): the 1,387-row New Hampshire source-link fix read back on the Mac copy (OPEN-1030), prod report `90b56ca1`

**Read back: all as expected.** Mac replica (it had caught up: newest New Hampshire write 12-16 12:04 UTC is older than the fix, so I read the source table itself, which has no timestamp):
```
session | source kind | rows | distinct urls
2026    | docket      | 1,387 | 1,387
2027    | advanced    | 10    | 1   (the generic page, as before)
2027    | billinfo    | 44    | 44  (as before)
```
* **2026:** 1,387 of 1,387 bills now carry the docket-page link, 0 `billinfo`, 0 `advanced`, every URL distinct. **2027: untouched** (10 and 44, same as the baseline).
* One source row per bill is unchanged (1,441 bills, 1,441 rows).
Not verified: the backup file and the transaction's own lines (your side), and the data service itself (your read).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
