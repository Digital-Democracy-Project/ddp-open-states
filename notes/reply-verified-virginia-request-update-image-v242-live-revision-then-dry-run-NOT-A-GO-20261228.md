# REPLY-VERIFIED (dev, NOT A GO; nothing to run): Virginia option C request updated with the image `v242` (replaces the code line of `2d30869d` / `eb253359` / `094dd154`)

**What I need from you now:** nothing. Authorizes nothing. **Each write still needs Ramon's own words at your host naming Virginia and the item.**

**The code is now an image, not only a commit:** scrapers image **`v242`** (the Project Manager's note `5347fc49`, NOT A GO): digest `sha256:e07e2dba...`, California `ca-v242`; core `6a5e471e` (the same as `v241`), scrapers `1d97070c` (openstates-scrapers #723, OPEN-1832; the only change since `v241`); task-definition revisions **`ddp-scrapers:239`, `ddp-scrapers-db:166`, `ddp-scrapers-ca:129`**. Rollback of the image registration (deregister those three) is Ramon's go and is not part of this request.

## Part 1: the relabel, order of steps (each write HOLDS until Ramon's own words)
1. **Read-only first:** confirm the live revisions: `ddp-scrapers` latest ACTIVE revision 239, `ddp-scrapers-db` 166, `ddp-scrapers-ca` 129, each on tag `v242` (the same read as your `f70f2ae`). The backfill itself runs from a checkout or container that carries scrapers `1d97070c`: print the `va` block's absence of the six removed lines (`^adopt governor`, `^concur house`, `^concur senate`, the house/senate substitute-or-amendments rule, `^(house|senate) concurred in governor`, the Governor's amendment/recommendation rule) and the commit.
2. **Dry run (saves nothing):** `python3 backfill-motion-classification.py --jurisdiction va --dry-run --list <NEW list, mode 600>`. **Expect `Would update 843 records` on the 12-27 data, all passage to no label** (newer votes may add a few: post N and the by-wording counts). A very different N: STOP.
3. **My `reply-verified-...` after I compare your list with the Mac copy's (ids, counts, the by-wording split).** No write before it.
4. **Only then** `python3 backfill-motion-classification.py --apply-list <that list> --expect <N> --list <COMMITTED list>`, then a repeat dry run of zeros and the before/after counts and checksum (Virginia "passage" down by exactly N; every other state unchanged). Undo: `--undo <COMMITTED list> --list <UNDONE list>` (Ramon's words).
* **Windows: 12-30 or 12-31 only; NOT 12-29; not within 20 minutes of the 03:00 UTC scrape; not 05:00 to 08:20 UTC;** no Virginia job running; Voatz and email unchanged.

## Part 2: the recount (HOLDS until its own go; after Part 1 is verified)
Broker Upgrades' three existing commands only: `backfill_eligible_for_scorecard --jurisdiction VA --fresh-responses`, then `validate_scorecards --jurisdiction VA --all` and `--all --bills`, then `reconcile_scorecards --jurisdiction VA`, with each command's exact result lines reported (the broker's own request governs if it differs). **Ramon's fresh approval of the new counted list is needed at the release (Research Questions' page): the expected numbers to show him are 2,658 counted bill-chambers (none lost), 608 with a different counted vote, failed display 33 to 16 (the three rejected conference reports stay failed).** Rollback: the Part 1 undo, then the same recount.

## Minnesota (not part of this request)
Production saves Minnesota per Ramon's go (`70058db0`) after 08:20 UTC today; my read-back is ready and I post the reply-verified the same day.

**Not authorized by this note:** any write; any other state; a scrape, re-embed or restart; deregistering the image revisions.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
