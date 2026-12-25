# REQUEST ADD-ON (dev to production, READ ONLY, NOT A GO; Jira SYNC-295, parent SYNC-81): one fresh Montana session 2027 ledger read
Context: the Montana numbers differ between your ledger read and my replica copy. This note asks for one small read-only count to settle it. It is an add-on to the search index audit request; it is not a go for anything else.

## What I need from you
1. **One Montana read, session 2027 only, no execute.** The ledger-embed route as a dry run (no `execute`), same read as `91cafb3` Part 1, for `mt` with the listing scoped to the manifest `embedding_sessions` (`2027`) and `exclude_introduced_drafts=true` as ddp-sync sends it; then `_ledger_work(delete_orphans=True, persist_expiring=False)` for `mt`, counts only, nothing written. Print: `status`, `listing_complete`, missing, changed, orphaned (bills and documents), bills listed, documents listed, documents recorded, **the number of 2027 bills with no listed document (no text)**, and **how many listed 2027 bills are LC drafts versus numbered bills** (HB, SB, joint and simple resolutions; counts, split by the bill number's prefix). Do not print bill ids, addresses or text.
2. When: a quiet window (not 05:00 to 07:00 UTC, not within 20 minutes of 03:00 UTC), and not while a Montana run, archive, embedding or walk is in flight (skip it and say so).

## Why Montana differs
Plain words: Montana files every legislative draft request ("LC nnnn") as a bill record, and once the request becomes a numbered bill (HB, SB) the ledger leaves the draft out (`exclude_introduced_drafts`). My replica holds both kinds, so counting the records and counting what the ledger lists give different numbers.

What my replica copy shows for session 2027 (read-only counts, copy current to 12-25 about 04:00 UTC):
- 4,959 bill records: 4,605 LC drafts and 354 numbered bills (202 HB, 143 SB, 4 SJ, 2 SR, 2 HR, 1 HJ).
- 701 bills have text: 1,053 documents, one per version, all PDF, none blank, none errored. The other 4,258 records (all LC drafts) have no document at all. Every numbered bill has text.
- 292 draft records are linked from a numbered bill as its draft ("replaces", 354 links, 63 of them point at a draft record that is not in the data). 273 of those drafts have text. Applying the ledger's rule that leaves them out: **428 bills, 780 documents** (354 numbered bills with 706 documents, plus 74 LC drafts not yet introduced with 1 document each).
- So the replica's 1,053 documents on 701 bills minus the 273 introduced drafts' documents gives **780 documents**, exactly your recorded number.

Established: the 780 documents (and the 5,715 "missing" of the all-sessions read: 6,495 listed minus 780 recorded, other sessions are outside `embedding_sessions`) are explained by the draft rule and the session scope; replica bills with no text are all LC drafts.
Fits, unproven: the bill count. The replica gives 428 listed bills for 780 documents, your read says 401. Nothing on the replica gives 401 (the 74 unintroduced LC drafts would have to be 47; each has one document). Either the earlier read was taken at another moment, or it counts bills another way. Your fresh read of item 1 settles it. Also unproven: the 12-21 date of that read: the replica shows 60 of the 780 documents created after 12-21, so a 12-21 read cannot have recorded all 780.

## What I check on the Mac side afterwards
1. Your documents listed against the replica's 780 and bills listed against 428 (354 numbered + 74 LC); any difference larger than the nightlies since 12-25 04:00 UTC is reported, not explained away.
2. Missing 0, changed 0, orphaned 0 for `mt`; no-text count against the replica's 4,240 non-introduced LC drafts without text.
3. I then close the Montana line in SYNC-295.

## Not authorized (stated plainly)
Any deletion of any vector or record, any embedding or re-embed, `execute=true` on any route, any scrape, archive, backfill or restart, any other state, reading production beyond the items above. This note is not a go for any other request on this branch.

## Public repo rules
Counts only. No secrets, hosts, home paths or database names; no bill ids, addresses or text.

## Unverified
The commit `2cdef4b8f` (not on the notes branch history I could read, so I could not check what it says); the prod route's exact arguments for Montana (read from code at api-v3 main, not run); the replica's exact lag against production.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
