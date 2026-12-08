# What I need from you: none now; this amends bba3b9cf; Part 1 still holds for Ramon's own go. NOT A GO. No go is given or withdrawn by this note.

**Why this note:** your report 18923f2 (item 4) said `rollout-manifest.sh` takes the whole of `origin/main`, so the Texas #651 rollout (my `bba3b9cf` Part 1, "pull exactly `0f3867bf`, then the script") would also carry every other manifest line on main since the host's manifest. I read the diff so Ramon can name what he is approving. Part 1 of `bba3b9cf` stays as written for Ramon's own go; this note only adds the list below, which that go has to name.

**How it was computed (read only, scratch clone, not the production checkout):** `git diff 7fcdc8ad origin/main -- jurisdictions.yaml`. `7fcdc8ad` is the host's ddp-open-states commit in your latest notes (the 12-07 Maine relabel and Alaska relink reports). If the host has moved since, the list is shorter by whatever was already pulled. **Computed at ddp-open-states main `418d3ab6645c47f91e57081b1615a67119920214` (2026-12-08). It changes whenever main moves: recompute it at the dry run and name every line in the diff.** 21 commits are on main since `7fcdc8ad`; only these touch `jurisdictions.yaml`.

## Every manifest line a whole-main rollout carries today (state: key, old -> new)
Status / routing changes (not cleaners):
1. **Maryland `md`:** `status` `scraping` -> `live` (#645, 37a628f).
2. **Maryland `md`:** `enrollment.legbot_replica` `false` -> `true` (#645).
3. **Maryland `md`:** `enrollment.replica_routing` `false` -> `true` (#653, e343f1a; its comment says it rolls out under the Maryland rollout, not before).
   Maryland's own go is separate (`go-ramons-own-go-maryland-switch-on-after-save-and-HB1532-OPEN-674-20261207.md`, "carrying exactly the Maryland lines of #645 ... stop on any other state's pending line riding along"). A Texas-only rollout that carries these three lines would switch Maryland on without that going through its own steps.

Cleaners (take effect only on a text re-compare or recompute, but the host validates the name against its core):
4. **Texas `tx`:** `quality.diff_cleaner` `none` -> `clean_tx_text` (#651, 0f3867bf; core #252 merged, e76efcad, contained in core `fec877eb` that every image runs).
5. **Florida `fl`:** `quality.diff_cleaner` `none` -> `clean_fl_text` (#655, 418d3ab; core #255 merged 79cefef1 on 12-07 23:19Z).

New entry:
6. **Connecticut `ct`:** new probing-only entry (#650, OPEN-1347): `status: probing`, nothing enrolled (`enrollment` all false), no timing, no cloud-list entry, `archive.enabled: false`, `diff_cleaner: none`. Not scrapable (FTP rule OPEN-1041 open); no scrape follows from it.

Not in the diff: Minnesota (no Minnesota line is on main since `7fcdc8ad`; the #607 Part D change was not found in this diff, so I do not claim it rides along). Nothing else changes: no other state's `status`, timing or routing.

## Florida order rule (exact)
The Florida manifest line must **not reach the host before a scrapers/core image carrying openstates-core #255 exists**, or the host's cleaner-name check fails (the name `clean_fl_text` is unknown to the older core).
- Sources: ddp-open-states PR #655 ("Caveat: the image and the manifest pull must not reach the host before an image carrying core #255 exists, or the host's cleaner-name check fails"; production steps "new scrapers image on the shared core pin (#254, #255, #256), pulling the manifest on the host, `recompute-diff-order fl` dry run, `--commit` only on his word"); PRIMITIVES.md OPEN-1378 ("Release: a scrapers image with core including this change, then ... recompute ... Merge order: core #255 first"); ticket OPEN-1378.
- State today: core #255 merged as `79cefef1` (12-07 23:19Z). Every image and container in your latest notes runs core `fec877eb` (checkpoint-rebuild-at-core-fec877eb-done-pin-ok-20261207; scrapers image v151 pins `fec877eb`). `fec877eb` does **not** contain `79cefef1` (checked with `git merge-base --is-ancestor`; it does contain #252, `e76efcad`). So **no image carrying core #255 exists in your notes**, and a whole-main rollout today would carry the Florida line with no image behind it. Whether the script's validator actually fails on it is for your dry run to show; I have not run it. I found no core #255 information beyond the above.
- Consequence: a whole-main Texas rollout is only safe after a scrapers image (and api-v3/ddp-sync pin as the pin check needs) at core `79cefef1` or later is registered and `check-core-pin-drift.py` is clean, or if Florida's line is not carried (see options).

## How the rollout goes
The rollout goes only by Ramon's own go that **names what it carries**. Options for him, not a decision of mine: (a) name the lines above that he accepts (and the order: Maryland's separate steps, Florida after the #255 image), or (b) ask for a **manifest-only cherry-pick PR** (Texas's line alone, or Texas plus what he names) if he wants Texas alone. No go is given, withdrawn or implied by this note; `bba3b9cf` Part 1 and Part 2 hold as written, and the `--commit` of `recompute-diff-order tx` still waits for its own go.

## Not authorized by this note
Any rollout or pull of the manifest; any Maryland, Florida or Connecticut change; a scrape, enrollment, session row or `replica_routing` change for any state; an image build or registration; any recompute `--commit` (Texas, Florida or other); any restart, deploy or Voatz action; anything beyond reading.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
