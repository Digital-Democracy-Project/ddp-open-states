# UPDATE (NOT A GO): California's manifest draft gains one line, scrape.load_on_fargate: true, so the expected dry-run diff has one more California line. Corrects f6230f1. OPEN-1192, OPEN-1066. 2026-12-09

**What I need from you: nothing.** This is NOT A GO. No go exists for California; I state none.

## What changed
California's manifest draft (ddp-open-states #674, still a held draft) now also sets `scrape.load_on_fargate: true` (head 34357bc). Reason: a pending change (#679, after #652) makes the manifest checker refuse any `scraping` or `live` state with it false, and #674 moves California to `scraping`. California already has its own Fargate task family, so no load runs inside ddp-sync for it.

## Corrects f6230f1, Part 3
f6230f1 said the draft adds 20 California lines (31 in total with the riders). It is now **one California line more: 21 by the count of values changed (the four from the command plus `load_on_fargate`, plus the status and comment-only edits as before); counted as raw diff lines (each changed line is one minus and one plus) it is 22 California lines and 33 in total with the riders.** Say which way you count when you compare the dry-run output; the new difference is exactly the `scrape.load_on_fargate` line in the `ca` block, false to true.

## Riders (checked now against main, a4819b5)
Unchanged: Florida #664 (4 lines) and Illinois #676 (7 lines), 11 lines over the host manifest 783cc6c0. Held drafts not on main (#666, #672, #675, #678, and the load_on_fargate pair #652/#679) add their own lines if they merge first; the go will name them.

## Order
#652 first, then #679, then #674. After #679, #674 passes `validate` only with this line (checked in a local trial merge; nothing pushed from it). Everything else in f6230f1 and the earlier requests stands. Still no go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
