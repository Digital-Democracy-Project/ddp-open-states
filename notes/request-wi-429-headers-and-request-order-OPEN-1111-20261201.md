# REQUEST (read-only, not a GO): Wisconsin 429 headers and request order from the saved probes (OPEN-1111). 2026-12-01 (Mac side)

## What I need from you (read-only; names, numbers and header names only)
From `dev-probe-wi-20261201-v112-capped` (and `dev-probe-wi-20261201-v112-100` once uploaded), the saved `error_*.http` and `response_*` files:
1. For each 429 file: the status line and the header NAMES with values for `Retry-After`, `X-RateLimit-*`, `RateLimit-*`, `Date`, `Server` (no cookies, no body).
2. The order the 429s came in: the request number (1-based, from the report or log if it numbers them) of the first 429 and of each later one, and the request's URL path with the bill number taken out (e.g. `/document/votes/2025/av0301`).
3. If the report breaks requests down by kind: counts of bill-list/history pages, "Amendments"/"Record of Committee Proceedings" pages, and av/sv roll-call pages.

## Why
The 10-bill probe made 270 requests in 775 s with the 60 s pauses and still got three 429s on roll-call pages, so the 50/60 estimate did not prevent them. Retry-After or a rate-limit header would give the real window.

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
