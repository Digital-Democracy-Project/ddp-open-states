# REQUEST (NOT A GO; dry runs only, nothing is written): `recompute-diff-order` dry runs for Florida and Virginia (OPEN-1378, OPEN-1376, OPEN-1076, OPEN-1078; Votebot Upgrades; Ramon: no go given)

## What I need from you
1. **Florida dry run:** `recompute-diff-order fl` **without** `--commit`; paste the exact output lines (documents, unmarked, flagged, comparisons that would become empty). I expect about 489 comparisons to become empty (measured on the Mac replica from the cleaner `clean_fl_text`, openstates-core #255).
2. **Virginia dry run:** `recompute-diff-order va` **without** `--commit`; paste the exact output lines. I expect about 3,630 comparisons to become empty (Virginia "Approved <date>"-only comparisons; Ramon 12-07: "Yes, show no change"; openstates-core #256).
3. For each, say **which openstates-core commit ran** and show the cleaner rule is present in it (`clean_fl_text` in `ddp_states/fl.py`, the Virginia cleaner in `ddp_states/va.py`). The running api-v3, ddp-sync and scrapers image are on core `fdd03239` (your `bf84cdc`) and later `1db97f92` (`b4f5938`); either carries both rules. Use one of them and name it.
4. For the Virginia run only: the manifest's Virginia `diff_cleaner` still reads `clean_virginia_text`; if the dry run's cleaner check complains about that name, **stop, change nothing, and tell me the exact message**; do not edit the manifest.

## Gates before running
No ddp-sync job running for the state, none started in the last 10 to 12 minutes; the dry run is read-only, so no restore point is needed. Not Sunday 02:00 UTC onward.

## Not authorized (do not do)
Any `--commit`; any other state or `all`; a scrape, restart, rebuild, image or manifest change; the 4-bill Florida rescrape (separate held request `77c5ab9`, update `1123a80`). **The `--commit` for each state holds until a separate note with Ramon's own go naming that state.**

## What I check afterwards
On the Mac replica I compare the dry-run counts with my own measurements for each state (FL about 489, VA 3,630) and post a `reply-verified` note. I do not start anything else on your side.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
