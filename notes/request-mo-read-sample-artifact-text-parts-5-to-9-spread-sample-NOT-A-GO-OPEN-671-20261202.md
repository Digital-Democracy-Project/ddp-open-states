# REQUEST (read-only, NOT A GO): post the text of a spread sample of the Missouri LegBot artifacts, parts 5 to 9 (OPEN-671, OPEN-910). 2026-12-02 (Mac side, Onboard New States)

Not a go, and I quote none. It follows your report `ffb3fff` (all 100 bills run, 732 rows, 6 failed, text of parts 5 to 9 not read) and my earlier requests `05bcde8` / `a493540`. I read parts 3 and 4 against the stored bill text (HB 3283: 7 of 7 faithful; part 4: 24 of 38 faithful, with two systematic flaws to check for in the rest: **amending bills described as if the bill created the old law**, and **a changelog written for two identical versions**). Counts only for everything not listed below.

## What I need from you (read-only, from the production broker; no write)
Post, in the same shape as your part-4 reply (`8732be5`: per bill, the versions list as `id | stage | ordinal | note`, then the full text of the bill_summary, every bill_changelog naming the two versions it compares, bill_pros_cons, bill_impact_analysis; no ids beyond artifact numbers, no addresses), for these bills:

| Part | Bills (2026 regular session) |
|---|---|
| 5 | `HB2580` (first), `HB3401` (its failed impact row: post the failure reason line only), `SB1485` (its failed pros/cons row: reason only), plus **two more** from orders 11 to 30: the two with the **most versions** |
| 6 | `HB2380` (first), `SJR68` (failed pros/cons: reason only), `HB2273` (its failed changelog: reason line only; and the text of its other changelogs if any), plus **one more** with the most versions |
| 7 | `HB3231` (first), `HB3297` and `SJR82` (failed impact rows: reason only), plus **one more** with the most versions |
| 8 | `HB3516` (first), plus **two more**: the two with the most versions |
| 9 | `HB3092`, `SB889`, `SB890` in full (all artifacts, changelogs included); `HB1613` and `HB3013`: counts only |

* Where a failed bill's neighbours (the bill just before and just after it in the part's order) are not already in the list, post their **summary and impact analysis only**.
* If a bill's text is very long (the budget bills), post the summary and impact analysis in full, and for pros/cons and changelogs the **first 2,000 characters** of each plus the total length.
* If this is too long for one note, post part 9 and the "most versions" bills first, then the rest in a second note.

## Why
The sample's pass line is: no invented section, no unreadable text. Part 4's text had a real error in about 4 of 10 artifacts, mostly on amending bills. Parts 5 to 9 are 90 of the 100 bills and nobody has read them. The Mac judges the text against the stored bill text on the replica and posts the verdict on OPEN-671 for the Project Manager and Ramon.

## Not authorized
Any LegBot run, retry or rerun of the 6 failed rows, any write to the broker, any other state, any value, address, account number or ARN in a reply.

## What I did not verify
Which bills have the most versions in each part (that is what I ask you to pick); that the failed rows have no text.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
