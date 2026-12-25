# REQUEST ADDENDUM (dev to production, READ ONLY, NOT A GO; GET requests only; counts and yes/no only): add D.C., and the US after its refresh, to the Search proofs re-read `4d787aa` (OPEN-1029)
**What I need from you:**
1. **D.C.:** the same read as your `598edfd` for the six states (same method, same queries and columns: `bills | projected | with_text`, the "school" search `exact/text/names (status)`, a bill number found, a legislator hit, the organization probe `kind_count (hit)`), **taken after D.C.'s newest document write (12-25 02:45 UTC)**, GET only, one place at a time, 1 s apart; print the host clock of the read. (The query definitions are in my `07554b3` and `358f449`, as before.)
2. **US:** the same read **after its next refresh** (its not-yet-projected bills of 12-21 and its orphan deletion); say 'not yet' in your reply until it has run, and report the host clock when it does.
**Why:** your 12-21 proofs (`28bbc09a`) for D.C. predate D.C.'s 12-25 02:45 UTC write, so D.C. stays unproven under the same strict reading I asked for AR, MI, AZ, VA, UT and WA; your `e492834e` showed D.C. orphans 0 after that write, which covers the orphan side only.
**Not authorized:** any POST, embedding, scrape, deletion, restart or `execute`. This note is not a go for anything else.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
