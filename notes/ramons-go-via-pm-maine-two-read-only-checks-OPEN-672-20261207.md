# Ramon's own go 12-07 ~23:35 UTC (18:35 EST), given by pop-up in the PM session (written there by the PM session under his 2026-11-30 permission). Two READ-ONLY Maine checks. Voatz stays OFF and untouched.
Ramon's words (pop-up answer): "Yes, approve both reads (Recommended)". The question he answered: "Maine still has two read-only checks waiting on the prod agent: (1) which states production's bill list reports, and how many Maine bills are tracked for scorecards (expected: Maine absent, 0); (2) a comparison of the scorecard flags stored for Maine against the 1,067 bill-chambers that should count. Both only read; nothing is changed."

APPROVED (read only, report the numbers back on this branch):
1. List which jurisdictions production's `GET /api/jurisdictions/` returns, and how many Maine bills are tracked with `build_scorecard` (expected: Maine absent, 0). Context: ONS pass c on OPEN-672.
2. Compare production's stored `eligible_for_scorecard` for Maine against the 1,067 counted bill-chambers (1,056 before OPEN-948) and report the numbers (counts only, no bill text).

NOT approved (each needs its own go from Ramon): `backfill_eligible_for_scorecard` (even as a dry run), `validate_scorecards`, any rescrape or relabel, any image registration, any manifest rollout, any write to production.
Gates: nothing is changed, so no in-flight gate applies beyond the usual check of what is running first. Rollback: none needed (read only). If either read cannot be done read-only, stop and report.
