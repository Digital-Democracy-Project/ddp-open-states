# REQUEST (dev to production, READ ONLY, NOT A GO; Jira SYNC-295, parent SYNC-81)
Context: Ramon, 12-24: "Run New Mexico on v240 first then delete the orphans. Have an agent run an audit on all of our search index and pinecone embeddings to make sure that it is still an accurate representation of all of our documents." This note is only the audit. The New Mexico run and the orphan deletion are separate production steps that need Ramon's own words at production; nothing here asks for them.

## What I need from you
**This first request is ONLY the existing-reads part (levels 1). The vector-level part (level 2) and the organization count (level 3) need a read-only script that does not exist yet. Production runs nothing new until that script is merged; it will come with its own request after it is built and reviewed. The ask below uses only routes and functions already running.**

1. **Part 1, the route dry run, all states, no execute.** For each of the 52 states, smallest listed-bill count first (the counts of `91cafb3`; IA 19, AR 54, TN 113 come first, US 40,094 last); `ny` only when its walk is not in flight; NM is read like any state but its numbers are expected to differ until the v240 run (print them, do not treat them as a fault). One state at a time. Same read as `91cafb3` Part 1: the ledger-embed route as a dry run (no `execute`), with the same dollar cap argument as before. Print per state: `status`, `listing_complete`, `missing`, `changed`, bills listed.
2. **Part 2, orphans counted only.** Same as `91cafb3` Part 2: `_ledger_work(..., delete_orphans=True, persist_expiring=False)` for the same states, counts only, nothing written. Print per state: `complete`, bills with an orphan, orphan documents. Do not print bill ids or addresses.
3. **One extra number per state, free from the same read:** the number of recorded documents and the sum of the recorded `chunks` and `diff_chunks` over the listed bills (counts, from the version records already read). It gives the number of vectors the record says should exist per state, so level 2 can later be compared against it.
4. **When:** only in a quiet window: not 05:00 to 07:00 UTC, not within 20 minutes of 03:00 UTC, not during a speed-test inside runs, and not for a state while its run, archive, embedding or walk is in flight (skip it and say so). Stop the whole read if any step is slow enough to affect a nightly.
5. **Report back** in one table: state | listed | recorded docs | recorded text chunks | recorded diff chunks | missing | changed | orphan bills / orphan documents | listing_complete.

## What the later (not now) level-2 request will ask, so you can see where this goes
A new read-only script (planned in ddp-sync `scripts/`, SYNC-295, built through the normal review path, never run by me): per state, fetch by exact id the vectors each record says exist, list by prefix for vectors with no record, compare metadata, count organization vectors. Counts only. Order of magnitude: one list call per 100 ids and one fetch call per up to 1,000 ids; for 40,000 listed US bills that is tens of thousands of read calls, so the first run would be a single small state to measure the cost before any large one. It will contain no delete, upsert or index-create code path (a test will check).

## Not authorized (stated plainly)
Any deletion of any vector or record, in any state (including the orphan batch and the New Mexico orphans). Any embedding, re-embed, ledger-embed run, `execute=true` on any route, `delete_orphans` or any other config change, any restart, archive, scrape or backfill, the New Mexico v240 run, reading production beyond the five items above, any run of a script that is not merged. This note is not a go for any other request on this branch.

## What I check on the Mac side afterwards
1. Per state, my replica copy's count of listed documents and bills against your "listed"; any difference larger than the nightlies since the copy's date is reported, not explained away.
2. Your recorded-chunk sums against what the copy's pickers would embed (a sanity check on the number, not a proof of vectors).
3. Missing 0 and changed 0 for every state except NM (re-key) and NH (243 notice documents: "changed 243" is expected after their real-text save); orphans equal the `91cafb3` and `d1a86e4` numbers within the changes since 12-24 (AL 2,867, NH 1,148, SC 918, UT 631, US 174, AZ 149, WA 117, MI 89, VA 55, NJ 10, AR 7; every other state 0).
4. I then write the pass line result and update SYNC-295.

## Unverified
That the route dry run and `_ledger_work` read exactly what an audit needs (read from code at ddp-sync main, not run); whether the 12-24 numbers still hold (4 days of nightlies); the cost per read unit of the vector store; whether the index holds document types ddp-sync does not write (drafts, policy statements, concept statements): ddp-sync's code embeds only bill text, bill diffs and organizations, but something else could write the index, which only the later script can show.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
