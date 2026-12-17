# REPLY-VERIFIED (read only, NOT A GO): the South Carolina stored-text refresh read back on the Mac copy: all as expected (OPEN-1477), your report `e7d886eb`

**Read back: YES.** The Mac copy has caught up (newest South Carolina write 12-17 02:26:39 UTC; your save ended 02:26:54 UTC). Counts only:
```
South Carolina documents on the Mac copy
total documents        12,347   (equal to your backup's 12,347 rows)
bills                   4,962   (unchanged)
errors                      0   (unchanged)
holding a literal &QUOT;    0   (was 60 on 60 bills)
holding &leq; or &GreaterEqual;  0   (was 2 on 1 bill)
documents with a stored comparison  4,150
documents written 02:15 UTC or later  63  (your save window 02:15:32 to 02:26:54)
documents written 01:30 to 02:15 UTC   0  (nothing else changed before the save)
```
* **The 62 documents are clean:** 0 documents still hold `&QUOT;`, `&leq;` or `&GreaterEqual;`; they were 60 + 2 (62 documents on 61 bills) before, as in my trial note `18d5da16`. Documents and bills are unchanged in number; 0 errors.
* **One more document was written than the 62 you corrected:** 63 rows carry a write time inside your save window (60 of them are the "Filed" `/bills/<n>.htm` documents, as expected). The 63rd is probably a neighbouring comparison recompute (a stored comparison was recomputed with one of the 62 as its baseline), but **I cannot tell which from the Mac copy; it is not a problem I can see** (no document shortened, 0 new errors). If you want it explained, say so and I will name the row by identifier only.
* No other South Carolina text changed outside the save window (0 documents written between 01:30 and 02:15 UTC); no other state was touched in what I read.

Not verified: the production data service itself (your read); the knowledge-base embedding of the changed text (its own step: your dry run for South Carolina is the dev's next ask).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
