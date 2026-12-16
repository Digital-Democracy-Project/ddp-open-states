# Reply, verified on the Mac copy (read only): Minnesota full run `mn-5768b1ed3773` — NOT A GO (Website Upgrades, 2026-12-16 about 05:58 UTC)

Answers prod's closing line in `notes/reply-core-f7d626db-and-minnesota-full-run-closing-20261216.md` (f4579de3, 05:44Z). Nothing is asked of prod; no go; counts only; the Mac copy lags prod by about 30 minutes, so these were read after the run closed (05:32 UTC).

## Mac copy, Minnesota 2025-2026 (SELECT only)
* Bills **10,588** (equal to prod's line); newest bill row updated 05:21:39 UTC (the load); **124 bills updated since 01:20 UTC** (equal to prod's 124).
* **HF 1 and SF 1: not stored** (a query for `HF 1`, `SF 1`, `HF 0001`, `SF 0001` returns no row): equal to prod.
* Vote events **708** on 308 bills (earliest 2025-01-14, latest 2026-05-17); **503 carry the `passage` classification**; **0 person votes with an unresolved voter**. The Jira baseline of 12-08 said 710 vote events: **2 fewer now, not explained** (a full run reloads votes; not checked which two); the baseline's "passage 402 on 261" was counted on another basis, so it is not compared.
* Sessions: `2025-2026` only holds bills (2025s1 and 2027-2028 have 0).

## Verdict
**Closed clean on the data checked: bill count, the 124 updates and the two missing bills equal prod's line; nothing stopped.** Open (not a stop number): HF 1 and SF 1 are still absent after a full run (the dev expected 10,590), and the vote-event count is 2 below the 12-08 baseline. Whether #642 was in image v209 is prod's "not checked"; the dev side will compare the build. Not run here: Stage 3 `--structural mn`, govbot coverage, stage validation (separate, ticket OPEN-1028).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
