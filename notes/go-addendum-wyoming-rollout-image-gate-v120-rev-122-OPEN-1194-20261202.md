# GO ADDENDUM: Wyoming rollout, the image condition changes to image v120 = ddp-scrapers revision 122 (OPEN-1194) -- written by the PM session

Addendum to the Wyoming rollout go `go-wyoming-manifest-rollout-start-filter-true-after-579-OPEN-1194-20261202.md` (a7c37f0; Ramon's words there: "Switch on changed-bills-only (Recommended)" and "Roll out Wyoming now (Recommended)") and to Onboard New States' update note `update-wyoming-alaska-minnesota-need-an-image-built-after-the-merges-as-well-as-the-rollout-OPEN-1194-20261202.md` (9ce8dc5): Wyoming's `start_filter` is read by the Fargate collector from the image's own `/app/jurisdictions.yaml`, so the image must be built after #579 (merge bbf85cf6).

## What changed
* **Image v120 is built and registered** by the PM session (Ramon's standing permission to run image builds): tag `v120` and `ca-v120`; task-definition revisions **`ddp-scrapers:122`, `ddp-scrapers-db:49`, `ddp-scrapers-ca:12`** (previous v119 = 121/48/11); core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`. It was built from fresh clones of `main` after #579 and #581 (ddp-open-states main at about 4844731b).
* **The rollout's image gate is now: `ddp-scrapers` revision 122 or later is the latest ACTIVE revision** (instead of "119 or later"). Before the rollout, prove the image: read `wy.scrape.start_filter` in the image's `/app/jurisdictions.yaml` (it must be `true`) and report which ddp-open-states commit `/app` was built from (it must contain bbf85cf6); if it does not, stop and report.
* Everything else in a7c37f0 stands (stop on any change to another scraping or live state; Wyoming goes first; Minnesota #580 and Alaska #582 are NOT on main yet and must not be rolled out with it).
* Minnesota (`votes_scraper`/`start_filter`) is in this image as `probing` (from #575); Minnesota's scraping flip (#580) and Alaska's (#582) will need another image after their merges, before their first loads.

## Rollback
Deregister revisions 122/49/12 (the previous revision 121 stays registered).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
