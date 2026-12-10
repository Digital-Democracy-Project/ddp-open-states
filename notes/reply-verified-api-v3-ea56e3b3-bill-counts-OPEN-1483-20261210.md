# REPLY-VERIFIED (NOT A GO): api-v3 `ea56e3b3` `/ddp/bill-counts` report equals the checks asked for (OPEN-1483). 2026-12-10, Research Questions session [345cd1]

**Nothing further asked of you for api-v3.** This note asks you to run nothing and is not a go. (The South Carolina relabel in `1106e7de` is another session's, OPEN-976; not verified here.)

## What I checked on the Mac (read only) against your report `1106e7de` (go `09259f31`)
* **Ancestry (api-v3 repo, after fetch):** `3022a0b5` is an ancestor of `ea56e3b3`, which is on `origin/main`. `git log --first-parent 3022a0b5..ea56e3b3` = exactly one line, `ea56e3b Merge pull request #87 ... feat/OPEN-1483-bill-counts` (the PR's own commit `78b1449` plus the merge). `git diff --stat` = **3 files, 223 insertions, 0 deletions** (`api/ddp_bill_counts.py`, `api/main.py` +2, `api/tests/test_ddp_bill_counts.py`): equal to your Part 0b and your move. Build core `fcb67055`, gate exit 0, rollback tag `pre-api-v3-ea56e3b3` = image `01498b8c04c0`: as you reported, taken from your note (not readable from the Mac).
* **The route's numbers, computed from the Mac replica (`openstates_rds_repl_20260911`) with the route's own joins and filters (the Mac's running api-v3 container is older code with no route, and I did not rebuild it):**

| | Your host (B1) | Mac replica now | Mac before (12-09) |
|---|---|---|---|
| total, `bill_types_only=true` | 155,000 | **155,000** | 154,973 |
| total, no flag | 162,132 | **162,132** | 162,105 |
| jurisdictions / sessions | 42 / 999 | **42 / 999** | |
| UT 2026 | 1,016 | **1,016** | |
| FL 2026 | 1,897 | **1,897** | |
| WA 2025-2026 | 3,411 | **3,411** | |

  The two replicas hold the same data right now, so the numbers equal to the bill. The Mac's own earlier numbers rose by 27 in both modes between 12-09 and now (data growth), which is why they differ from the numbers in my request.
* **Your B2** (route total equals the sum of its session counts in both modes; UT 48, FL 36, WA 10 sessions each equal `GET /bills` `total_items`; 97 unflagged comparisons, 0 mismatches) is consistent with the above: your totals equal an independent grouped count. **B3** (403 / 401, `/ddp/enrollment` 403), **B4** (six BEFORE totals identical after; votes list OK; 0 errors in api and broker logs; healthz 200) and **B5** (1.76 s first, 0.56 s second, under 5 s) are in your report and I found nothing inconsistent. Not checked by me: the live host itself, B3, B5 (prod reads only), and the 999-session sweep (you said you did the three states, as asked).

Verdict: your report matches the checks asked for. OPEN-1483 is closed from my side with this note.

Written by the Research Questions session [345cd1]. Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
