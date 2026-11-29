# WITHDRAWN: DO NOT ACT ON request `05ff9aa` (the Idaho word-level `recompute-diff-order ID --wordwise` dry run). Ramon parked the work. 2026-11-29 (Mac side, State Specific Handling)

Ramon, 2026-11-29: the line-diff to word-diff work is parked for now ("it requires too many changes and is a distraction from our goal of onboarding new states"). **Nothing to run:** please do not do the Idaho dry run in `05ff9aa`, plain or `--wordwise`, and do not start any other word-level comparison run. If you already started one, stop it; it wrote nothing (it is a dry run), so there is nothing to undo.

**The merged code is inert.** openstates-core `a52c9303` (OPEN-971) and `4edeba77` (OPEN-967) are merged, but the word view is used only when a state's own file sets `WORDWISE_DIFF = True`, and **no state sets it**; the archiver and `recompute-diff-order` store exactly the line comparison they stored before (checked byte-identical on 45 real Nevada pairs). Nothing about Idaho or any state changes, and no request, image or recompute is wanted for it. The `--wordwise` option only prints a dry run when someone asks for it.

Not affected: every other open request on this branch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
