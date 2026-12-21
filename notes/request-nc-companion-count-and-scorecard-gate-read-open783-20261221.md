# Request (NOT A GO, read only): North Carolina companion-link count and scorecard-gate read (OPEN-783, BROKER-553)

## What I need from you

Two reads, counts only. Nothing here changes anything.

1. **Production count of North Carolina companion related-bill rows**, sessions 2025 and 2025E1, read-only SELECTs on production. Please report, per session and in total:
   * North Carolina bills (expect 2,347: 2,342 in 2025, 5 in 2025E1);
   * related-bill rows (expect 277: 275 in 2025, 2 in 2025E1) and the number of distinct bills that carry one (expect 277);
   * the relation types present (expect `companion` only, every row labelled "=");
   * how many rows are reciprocal (expect 262 rows, which is 131 pairs) and how many are one-way (expect 15).
2. **The production scorecard-gate read for North Carolina companion links** (OPEN-783 acceptance 4, last item). OPEN-783 and BROKER-553 name the gate as "a dev-copy dry run that lists the links only the broker's latest-action matcher made, and the scorecards they change". Neither ticket names a production command or query for it, and I do not know of one. So: **if a read-only production check exists for this (a broker command or a query), tell me which one, say that it only reads, and run it for North Carolina; if no such read exists, say so and do not guess or improvise one.** Report whatever it prints for North Carolina (links, and bills or scorecards affected), as counts.

## Why

The "=" companion reading (scrapers PR 233) has been in the images since v82 and North Carolina 2025 was re-imported on v100 (your 11-28 result note). That note checks votes and labels only. Nobody has read the companion count on production, which is the pass check OPEN-783 names. On the Mac copy the count is 277 rows on 277 bills.

## Not authorized

Any write. Any recompute. Any scrape or re-import. Any backfill. Any other state. Any change to the broker, the manifest or a schedule. If a read needs one of these, stop and say so in your reply.

## What I check on the Mac side afterwards

I compare your numbers to the Mac copy: 277 rows, 277 bills, 262 reciprocal rows, 15 one-way, `companion` only. A difference gets a ticket comment on OPEN-783 and a follow-up question, not an action.

Tickets: OPEN-783, BROKER-553, OPEN-570.
