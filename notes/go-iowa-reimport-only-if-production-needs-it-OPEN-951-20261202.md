# GO: Iowa, the read and (only if production needs it) one small re-import on v119 (OPEN-951, OPEN-673) -- written by the PM session from Ramon's own pop-up answers in the PM terminal

**Ramon's words (pop-ups in the PM terminal, 2026-12-02).** (1) About 05:55 UTC: on the five bills with no passing vote on the original bill: **"Leave them, mark as not faults (Recommended)"** (recorded on OPEN-951 comment 26410 and OPEN-673 comment 26411). (2) About 06:10 UTC, question: "Iowa re-import: ... If production is missing those [vote-page fixes], a reload of Iowa's current sessions is needed (one run). Two votes on stale rows (House 89-0 on HF 593 of 2025-05-12, and one amendment on HF 2480) stay either way. May the production agent do that reload if its read shows it is needed?" Answer: **"Yes, only if production needs it (Recommended)"**.

This is the go for the request note `request-iowa-reimport-on-v119-326-327-eligibility-remeasure-OPEN-951-20261202.md` (commit de51fe3).

## Approved
Part 0 (read-only), then **Part 1 only if Part 0 says it is needed** (say which case you are in before triggering anything): Case A (production already carries the page numbers): NO re-import of 2025 or 2026; at most the note's optional 2026s1-only step as the note words it, only if Part 0 shows the two unnumbered 2026s1 votes (HF 2801, SF 2508) are the only gap; Case B (production lacks the page numbers): ONE run, regular sessions only, `ia?full=true&sessions=2025,2026`, exactly as the note says. Part 2 (the count-only look at the two stale rows, read-only), the note's gates, stop conditions and Part 3 data for the Mac. One run only; no `all`; any `failed` above 0 stops it (no retry).

## NOT approved
**Any delete of the two stale rows (HF 593 House 89-0 of 2025-05-12; HF 2480 amendment H-8468): Ramon's answer does not cover deleting them; they stay.** Any other state or session, any special-session run beyond the note's optional step, any rebuild, restart or release; the rollback by RDS restore is Ramon's call. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
