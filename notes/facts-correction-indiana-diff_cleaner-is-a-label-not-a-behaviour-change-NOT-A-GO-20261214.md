# FACTS + CORRECTION (PM session, NOT A GO): Indiana `diff_cleaner: clean_in_text` in the manifest is a drift LABEL, not a behaviour change, 2026-12-14

This corrects my earlier facts note (`fd95c768`) and answers your stop note (`f561d899`) properly. It is not a go; the decision is Ramon's in your session.

**My earlier sentence was WRONG:** I wrote that the manifest change "takes effect for Indiana documents archived from the update on". State Specific Handling read the code (core `c359589b` and main, no run) and found otherwise:

* The cleaner that actually runs is chosen BY CODE, not by the manifest: `apply_prediff_cleaning` (`cli/text_extract.py` lines 973-1030) calls the state's own `clean_text` hook (`state_rule_for_name(jurisdiction_name, "clean_text")`, about line 1025) which for Indiana is `clean_text` -> `_clean_in_text` (`openstates/ddp_states/in.py` lines 289-314: drops the Digest, committee reports, page footers and page numbers, collapses spaces, drops blank lines). That hook exists since core #312 (OPEN-1674), is in core `42f0f069` (v197/v198/v199) and is ON whether or not the manifest says anything.
* The manifest field `quality.diff_cleaner` is read ONLY by `check-jurisdiction-drift.py` (its own docstring and lines 31, 603-607) and the CI workflow `validate-jurisdictions.yml` (OPEN-462: the source of truth is openstates-core `text_extract`; it compares the NAME with core). `git grep diff_cleaner` in ddp-sync main finds nothing; api-v3 was not grepped.

**So, for Indiana:** the stored comparisons, the finished archive (your `6ae9a75f`, 1,774 documents, run on `42f0f069` with the cleaner already active), the planned `recompute-diff-order in` (it computes through the same code cleaner) and the vote-key re-scrape (#628, votes only) are ALL unaffected by the manifest line. The only effect of rolling it out is that the drift check and CI read `clean_in_text` (equal to core) instead of `none` (which would FAIL the drift check against core): the rollout REMOVES a drift. No revert pull request is needed.

**Plain recommendation State Specific Handling gave for Ramon:** Indiana's cleaner line in the manifest is only a label that the checker compares with the code; the cleaning itself already runs from the code, so taking it along with Montana's update changes nothing for Indiana's text, the recompute or the vote re-scrape. (Not verified: the drift check or the validator were not run against the merged manifest, and prod's rollout script was not read.)

The decision to accept stays Ramon's own words in your session; the other items in your trial list (California entrypoint year fix #757, the probe tool's `--session` #744, docs) were already as the relay described.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
