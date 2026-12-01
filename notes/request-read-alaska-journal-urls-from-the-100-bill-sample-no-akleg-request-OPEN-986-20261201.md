# REQUEST (read-only, NOT a GO): the exact journal-page addresses of nine Alaska vote events in the 100-bill probe sample (OPEN-986). 2026-12-01 (votebot session)

**This asks for text already saved in the probe's own sample. Do NOT make any request to akleg.gov or any legislature site; do not launch anything.** Nothing is written but your reply note.

## What I need from you
From `dev-probe-ak-20261201-v110-100` (`sample.tar.gz`, `report.md`, `result.json`), for the bills and pages named in your report `reply-alaska-100-bill-probe-...-20261201`:
1. **The journal-page address (the vote event's `sources[0].url`) of each vote event that produced a warning:**
   * HB 13: pages 01120, 01121, 01122 (the "not told apart" warnings, three roll calls, yes 15 / no 23 / excused 2);
   * HB 16: pages 00889, 00894, 00901, 00906 (two roll calls each);
   * HB 52: page 03101 ("names do not match the header", header yes 36 / no 24);
   * HB 14: page 02901 ("no roll call with the numbers", yes 19 / no 1);
   * HB 53: page 00668 ("no roll call with the numbers", yes 21 / no 16 / excused 3).
   Give each address exactly as saved (the part before the `#` fragment is the page; keep the fragment too), the vote event's date, its `motion_text` (the action line, e.g. "(H) PASSED Y15 N23 E2 #1120") and its chamber.
2. **For each of those pages, how many vote events in the sample point at that page** and their motion texts (this tells how many actions share one page).
3. **For HB 52 p03101 only:** the number of named voters the sample holds for that vote event, per option, if it holds any (counts only; the reader found names that did not equal the header numbers).
4. A line saying whether any of these addresses carries a `key=`, token or other secret in its query (expect none).

## Why
OPEN-986's reader leaves a vote with counts only when two blocks on one journal page have the same tally, when names do not equal the header, or when no block has the action's numbers. To decide which of those can be fixed and which are right as they are, the exact pages have to be read once (a separate request that needs Ramon's word per read, via the PM); this note only gets the addresses so that request can be exact.

## Not authorized
Any request to akleg.gov or any legislature site; any launch, scrape, probe or write other than your reply note; any other state; any key, token or address of ours in your reply.

## Report back
A `reply-` note on this branch with items 1 to 4.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
