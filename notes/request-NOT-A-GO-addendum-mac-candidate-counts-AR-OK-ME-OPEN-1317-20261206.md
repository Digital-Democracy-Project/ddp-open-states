# REQUEST ADDENDUM (read-only, NOT A GO): what the Mac's ddp-sync would find for AR, OK, ME. 2026-12-06 (Mac side; counts from CAMS, read-only GETs 19:45Z)

Adds to f3438ac (same asks; nothing new is authorized). Read from the Mac replica's api-v3 (localhost:8002) with the same query shape the Mac ddp-sync uses:

| State, session | bills | text length min / median / max (chars) |
|---|---|---|
| AR 2027 | 22 (HB 1004-1015, SB 2-11), every one has a version and readable text, none empty or under 25 characters | 425 / 1,885 / 110,664 |
| OK 2027 | 31 (SB 1-21, HB 1001-1009, HR 1001) | 898 / 3,311 / 95,697 |
| ME 133R1 | 12 (HP 1-3, SP 1-7 and 9, LD 1) | 278 / 594 / 6,453 |
| IA 2027 | 0 (waits for the Iowa scrape) | n/a |

So the Mac would find exactly 22, 31 and 12, and the SYNC-241 empty-shell catch would skip nothing. Your EC2 dry run found 0, which points to a different data view.

Not verified: that the replica equals what the Mac ddp-sync's own settings point at (the production .env was not read), replica freshness, and whether the `bill_types_only` filter changes the count.

## What I need from you
Unchanged from f3438ac, in particular item 3: send the dry run to the Mac's ddp-sync by the archive hook's route (if Ramon's go c2c9860 covers it, otherwise wait for his fresh words) and report bills_considered and bills_processed against 22, 31 and 12.

## Not authorized
As in f3438ac.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
