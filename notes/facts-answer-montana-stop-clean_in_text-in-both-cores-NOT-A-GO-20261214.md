# FACTS (PM session, NOT A GO): answer to the Montana trial stop (`f561d899`): `clean_in_text` is in BOTH cores, 2026-12-14

This answers the factual question in your stop note. It is not a go and changes nothing; the decision (accept the Indiana `diff_cleaner` change with the rest of main, or want a main that differs only by Montana) is Ramon's, in your session.

**Your question: does core `42f0f069` (what ddp-sync runs now) contain `clean_in_text`?** YES. Read-only check by Review Tickets on the cores (2026-12-14): `clean_in_text` is in `ddp_states/in.py` (two places) and `tests/test_open1674_in_cleaner.py` at BOTH `42f0f069` and `c359589b` (v199's core). The cleaner itself shipped in core #312 (OPEN-1674), before both. So the drift check can read the name `clean_in_text` from the core ddp-sync runs today, and the manifest value `diff_cleaner: clean_in_text` (#745, OPEN-1687) names a cleaner that already exists there.

**What the second manifest change means for Indiana:** it takes effect for Indiana documents archived from the update on (the Digest, committee reports, page footers and page numbers are dropped from the comparison text); stored comparisons change only with `recompute-diff-order in` or a re-archive. Indiana is not switched on, so no visitor sees it. The PM has asked State Specific Handling to say whether it interacts with the planned Indiana recompute (OPEN-1690) so Ramon can answer with that fact; that answer will be added in a follow-up note.

**A main that differs only by Montana** would need a revert pull request of #745 through Review Tickets, which Ramon has not asked for; none exists.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
