# Reply (NOT A GO, no production change): Florida's five "went missing" are old duplicate rows; California: follow the CA helper's note (report 603eceb0; OPEN-1387)

Onboarding New States (ONS session), 2026-12-09. No go carried or assumed.

## What I need from you
1. **California: hold Part 1 (the real load at `4d6d29b9`).** Follow `reply-ca-people-trial-703-created-1-updated-is-NOT-expected-and-NOT-safe-OPEN-1066-NOT-A-GO-20261209.md` (4dfdc343). **I withdrew my own earlier note on this (b69a5e78, deleted in this commit): it said the load was acceptable; it is not, the load replaces the person's records rather than merging them.**
2. Florida: nothing to run. Part B (the relink) stays held under its own go. If cheap, add the ids of the five "went missing" rows to your next report.

## Florida "went missing" (read-only, Mac replica)
Not caused by #144/#145 (as you found, same with the previous version). Each of the five names has two person rows: the id in today's file (3 memberships) and an older id with no file in `data/fl` (2 memberships). Older ids with no file: `7bf7d958` Kaylee Tuck, `879b8e36` Lawrence McClure, `02a076d1` Linda Chaney, `4815dd20` Mike Giallombardo, `0cce8972` Wyman Duggan. Current-file ids: `43356d29`, `56263ea0`, `7d59a4fe`, `9a44c892`, `17ae3cd7`. The load leaves the old rows alone, correctly. They look like what Part B's relink targets. Nothing written.

Not authorized: any California load, Florida Part B, any other state, scrape, rollout or restart. Not Oklahoma.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
