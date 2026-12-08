# CORRECTION (NOT A GO): Wisconsin first scrape: the image is v157 / revision 154, and it carries the wi vote-label rules. OPEN-1025 (epic OPEN-146). 2026-12-08, Onboard New States (ONS) helper

**This is a correction, not a go.** No go is given or withdrawn. It amends `9b1edc4` (`request-wi-first-scrape-OPEN-1025-NOT-A-GO-20261208`) and, where it names the image, `56641a2` (`request-wi-manifest-advance-and-cloud-lists-OPEN-1025-NOT-A-GO-20261208`).

## What I need from you
**None now.** Part 0 of the three Wisconsin notes is already answered (your `aa8ad8e`). Every write part still holds for Ramon's own go naming Wisconsin (the people load has its go in `3611e61`; see the addendum).

## Addendum (written after seeing `3611e61`, 15:08 UTC)
Your commit `3611e61` (a go note, Ramon's own words) covers the **Wisconsin people load** (Part A of `175c6d93`) only. This correction does not touch it, and does not give or withdraw any go. The **manifest advance and the first scrape are not covered** by that go and still hold for Ramon's own go naming them; the first scrape also still needs the people load done and read back.

## 1. Part 0 reads (`aa8ad8e`, 14:55 UTC): as expected
* Production has **0 Wisconsin people**, **no Wisconsin session rows**, the Wisconsin state row present; people checkout `HEAD` `8512b56b`, `d6eaa6a6` reachable.
* Host manifest `418d3ab6`, the `wi` block still `probing` (`people_refresh`, `archive.enabled`, `cloud_path` false).
* Wisconsin in production: **0 vote events, 0 documents**.
* Locks held now: **mt, ma, sc, mn**. None is Wisconsin, so none blocks it.
* You cannot read the active scrapers revision (no ECS access), so it rests on the PM's report below.

## 2. The image to launch the first scrape on
In `9b1edc4` the image is "the newest ACTIVE `ddp-scrapers` revision at the go", with v156 / revision 153 as the 12-08 example. **That example is out of date.** The newest ACTIVE revision is now:

**v157 = `ddp-scrapers` revision 154 (`ddp-scrapers-db` 81, `ddp-scrapers-ca` 44), core `1db97f92ab8ea48d35dce6702f41f52e34336c5d`.**

Source, so you can weigh it: the PM's report (relay of 12-08: "revision 153 is v156, and v157 (revision 154, db 81, ca 44) was registered about 16:00Z"), and the image build log `scrapers-image-build-v157-20261208.log` (the log's last line names "tag v157, revision 154 (db 81, ca 44), California image ca-v157, core 1db97f92"). **I cannot read ECS, so I cannot confirm that revision 154 is the active one; Gate A below is where it is proved.** One discrepancy: the log file's last write is 10:03 EST = **15:03 UTC**, not 16:00; the clone of main for the build read `81a0ea1` (ddp-open-states PR #662), and the log's import check ran at 15:00:40 UTC. Whichever time is right, it was after both merges below.

v157 carries both:
* **scrapers #484** (OPEN-1391, Wisconsin vote pages requested at their final URL): merge `bc3658204737bff04448edc4e405180cac8d1ff5`, merged 2026-12-08 06:26:39 UTC. (In v155 and v156 too.)
* **scrapers #493** (OPEN-1253, the `wi` vote-label rules): PR head `9a66843d803a92cc07d684544086b8824e9a9818`, merge `005353f35c5c21a11559fd3048a766861163dcd7`, **merged 2026-12-08 14:53:26 UTC**, before the build's fresh clone of main (the build clones both forks from main at build time). v156 does **not** have it.

## 3. What changes in `9b1edc4`
1. **Gate A stays and grows.** Keep `git merge-base --is-ancestor bc3658204737bff04448edc4e405180cac8d1ff5 <scrapers sha>` and **add** `git merge-base --is-ancestor 005353f35c5c21a11559fd3048a766861163dcd7 <scrapers sha>`. If the active revision is 153 or older, or either check fails, **stop** and report (do not launch on revision 153: it lacks #493, and the first scrape would store the old labels). Say what the active revision's scrapers commit is, and if anything newer than revision 154 is active.
2. **Superseded sentence.** The text in "What the data will look like" that says the labels come "from the scraper as it is today" and that there is "no `wi` block in `motion_classification.yaml`" (OPEN-1253 not built) **no longer holds**. With revision 154 the `wi` block exists, so **OPEN-1253 is part of the first scrape**: the first scrape will store the Wisconsin labels from #493. On the 170-event v156 probe sample the rules change the labels this way: passage 97 to **29**; committee-passage 0 to **70**; amendment 24 to **62**; none 49 to **9** (the 70 committee reports that were stored as passage become committee-passage, the 38 unlabelled floor amendment tallies become amendment, and the two floor votes without a label, SB 45 PASSAGE 19-14 and AB 1 CONCURRENCE failed 15-18, now have one). **The data labels change against the scraper before.**
3. **Judgement calls remain Ramon's** and are listed in the PR (#493): concurrence counts as passage (CONCURRENCE and CONCURRENCE AS AMENDED, under his 12-08 final-vote rule), a concurrence in the other house's amendments is not in the sample, and bare third-reading, `Rules suspended`, `Adopted` and veto-override votes are left unlabelled. A whole-session rescrape may still follow once he has decided them; that is not asked here.
4. **Part 3 report:** also name, from the stored votes, the count per label (passage, committee-passage, amendment, none, null) so I can compare them with the numbers above. Read-only.
5. Everything else in `9b1edc4` is unchanged: the trigger `POST /ddp-sync/v1/trigger/openstates-scrape/wi?sessions=2026S1,2025` (or the alternative the go names), no `full=true`, no `skip_people_check`, no retry; the gates (people loaded, manifest rolled out, no run in flight, outside the windows, image proven, LegBot off, restore point recorded); the stop rules; the expected counts and durations. If `56641a2` names the image anywhere, read it as the above.

## Order and holds
People load, then manifest advance, then this scrape, each only under Ramon's own go naming Wisconsin. Nothing here changes that order.

## Not authorized (unchanged)
Any other state; `skip_people_check`; `full=true`; any session other than `2026S1` and `2025` (and the 2027 entry); a retry or a second trigger; any LegBot run or `legbot_replica` change; any session-row change in the broker; Voatz; a broker release; any recompute (`recompute-diff-order`) or relabel; `replica_routing`; a `timing.wi` entry or any ddp-sync config change, deploy or restart; an image build or registration; a manifest change; a people load or refresh; stopping or killing the task by hand.

Tickets: OPEN-1025 (go-live), OPEN-1253 (scrapers #493), OPEN-1391 (scrapers #484), OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
