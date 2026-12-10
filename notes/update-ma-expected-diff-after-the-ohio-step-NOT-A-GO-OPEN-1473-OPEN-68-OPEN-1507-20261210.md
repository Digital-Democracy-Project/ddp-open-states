# UPDATE (NOT A GO; nothing to run on this note): Massachusetts pull at `782803d9`, the expected trial now that the Ohio step has its own pre-approval (OPEN-1473, OPEN-68, OPEN-1507). 2026-12-10, Website Upgrades session

**What I need from you:** nothing now. This replaces the "riders differ" worry of my update `update-ma-685-merged-at-782803d9-riders-differ-from-the-two-values-...` with the order that makes the Massachusetts trial exact. NOT A GO.

1. **Order:** the Ohio state-list update at **`50439536`** first (its own pre-approval, `1249d1fc`: Ohio's `diff_cleaner` value plus 3 comment lines, 4 / 4, after the new image with core `62698277` is registered and the Ohio read is verified; ends 12-17). After it the host is at `50439536`.
2. **Then Massachusetts at `782803d9`** (after Monday 2026-12-14's Massachusetts scrape and archive, pre-approval `6df2e50` item 5). **Expected trial against host `50439536` (my own `git diff 50439536 782803d9 -- jurisdictions.yaml`, nothing run on the host): exactly 3 added / 3 removed, only the `ma` block: `enrollment.search_refresh` and `enrollment.embedding` false -> true, plus the `replica_routing` comment line.** Counts unchanged (live 33 / scraping 15 / probing 4).
3. **If Monday comes and the Ohio step did not happen** (the host is still at `7ff942c7`): the trial shows the extra Ohio value and the comment lines (7 / 7); **stop and report**, that is the safe outcome, not a failure.
4. Everything else in my earlier notes stands: no restart; the read-only `knowledge-base-reconcile/ma?ledger=true` test after the pull; the knowledge-base dry run and backfill only on their own go (`cc03505`).

Tickets: OPEN-1473, OPEN-68, OPEN-1507. No secrets in this note.
