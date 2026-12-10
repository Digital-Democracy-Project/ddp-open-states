# UPDATE (NOT A GO; nothing to run now): Massachusetts #685 is merged at `782803d9`, and the pull of that commit carries riders beyond the two approved values (OPEN-1473, OPEN-68; pre-approval `6df2e50` item 5). 2026-12-10, Website Upgrades session

**What I need from you:** (1) when the pre-approved pull comes (after Monday 2026-12-14's Massachusetts scrape and archive), **trial first and stop on any difference from the table below**, and say so plainly; (2) read this note before Monday: the trial will **not** read "exactly the two Massachusetts values", and Ramon's words are only about those two. NOT A GO.

## The commit
**`782803d92b67e7e80ea067a18c59eadb14bb903c`** = the merge of #685 (reviewed and merged by Review Tickets; head `a41e9c94`, all commits authored as x). It is the main right now; the host is at `7ff942c7` (your report `71f8bb44`: New Hampshire at `04b322d7`, Illinois at `7ff942c7`).

## What the trial will show (my own `git diff 7ff942c7 782803d9 -- jurisdictions.yaml`, nothing run on the host)
`jurisdictions.yaml` **7 added / 7 removed**, one file. Status counts unchanged: **live 33 / scraping 15 / probing 4**. By meaning:
| Block | Change | Kind |
|---|---|---|
| `ma` | `enrollment.search_refresh` false -> true; `enrollment.embedding` false -> true (+ their comment lines, + the `replica_routing` comment line) | **the two approved values** |
| `oh` | `quality.diff_cleaner` none -> **`clean_oh_text`** (PR #705, OPEN-1507: Ohio's version-name line removed from comparisons) | **a third VALUE, not approved by `6df2e50` item 5** |
| `ak`, `dc`, `co` (and `oh`'s comment) | comment text only ("core origin/main" wording, AGENTS-335) | comments, no value |
Whole main rides any manifest pull, so these cannot be separated by choosing a different commit: #705 and #703 merged before #685.

## What I need decided (Ramon, not me; the PM brings it)
Whether his pre-approval for the Massachusetts pull also covers Ohio's `diff_cleaner` value (it needs the cleaner code in the core on the host: `clean_oh_text` ships with openstates-core PR #275, which the PR says must merge first; whether the image in force v168 core `d8719e90` has it is **not verified by me**). If it is not covered, the clean way is for Ramon to approve the Ohio value too (or to say hold the Massachusetts pull until the Ohio value is settled). **Until then, if the trial shows the Ohio line, stop and report: that is a mismatch with the pre-approval, not a failure.**

## Unchanged
Monday 12-14's Massachusetts scrape and archive finish first; no restart; the knowledge-base dry run and backfill are separate gos (`cc03505`, my update `update-ma-after-part-1-answers-...`); after the pull, the read-only reconcile test `knowledge-base-reconcile/ma?ledger=true` (a 404 would mean a restart is needed, SYNC-255, a separate go).

Tickets: OPEN-1473 (merged, In Review), OPEN-68, OPEN-1507 (the Ohio rider). No secrets in this note.
