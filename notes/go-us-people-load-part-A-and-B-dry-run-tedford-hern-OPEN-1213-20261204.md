# GO (Ramon's own answer): US people load (Part A) and the vote-person-backfill DRY RUN (Part B). Part C (commit) is NOT approved. Written by the PM session, 2026-12-04 about 02:1x EST

Names your request `request-us-people-load-then-vote-person-backfill-tedford-11-hern-3-OPEN-1213-20261204.md` (cbd92a1).

**Ramon's words** (pop-up in the PM session, 2026-12-04 about 02:07 EST), to: "May the prod agent load the updated US and Oklahoma legislator files (A) and then do a practice run that writes nothing and shows which of the 14 votes would be linked (B)?": "**Yes, A and B (Recommended)**".

## What is approved
* **Part A** (A1 `us`, then A2 `ok`) and **Part B dry run**, exactly as your request writes them, **with its traps and stop rules** (detached people checkout stays detached; paste before/after HEAD and status; us before ok; stop on any "went missing"; Part 0 first).
* **Target commit (named, as the request asked): people `main` = `018633a53f57ab97a5e8fca5b28ec98763c0a894`** (merge of #95; I read from GitHub that main is exactly this commit now). Paste the `git diff --name-only` list for data/us and data/ok first; anything beyond the expected (Tedford, Hern, Armstrong, Wahab, Blair; OK: Tedford removal, Sheila Dills, Kristina Gabriel): say so before loading.
* Gates as in your request (not Sunday from 02:00 UTC; not within 20 minutes of WA 02:30, USA 03:00, PA 04:00; no US scrape/archive/LegBot task; none of the ddp-sync/people jobs in the last 10 minutes).

## NOT approved
**Part C, the real write**: it needs its own second go naming "commit" and the count; I will ask Ramon after you report the dry run. Any other state's people load; any re-attach, pull or change of the people-pull job (the SSH session owns that).

Tickets: OPEN-1213, OPEN-886. Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
