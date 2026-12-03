# GO: Alabama one run and load on the latest image (Part 2 of `b31b864`, OPEN-1198) -- written by the PM session from Ramon's own Slack answer

**Ramon's words (Slack DM thread, 2026-12-02 20:39:01 EST = 2026-12-03 01:39:01 UTC), answering "May the production agent run it? ... Yes, run one Alabama run and load (recommended)":**

> "Yes, proceed"

This is the go that names the request note **`b31b864`** ("Alabama reload on image v123 (rev 125) and re-measure of the action date order, 5 bills"), and its update `af7be51` (Part B: the note's "revision 125" now means the **latest ACTIVE revision, 126 (v124)**, which includes 125's fixes).

## What is approved
* **Part 2 of `b31b864` exactly:** one ordinary Alabama scrape and load of session 2026RS on the latest ACTIVE `ddp-scrapers` revision (126, or 125 or later), with every gate in that note: record "now" (UTC) as the restore point; no Alabama run or lock in flight; no other heavy load or ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of the Sunday 02:00 UTC weekly start or a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); latest ACTIVE revision 125 or later, otherwise stop.
* **Part 1** (read-only baseline) before it, and **Part 3** (read-only re-measure, expected 0 mixed-order bills of about 1,507, plus HB 307's order) and the short `reply-` note after it.
* Policy chunks 12 to 18 (go 7c2501a) and the broker release (fffef49c) have their own gos and ordering: **one heavy load at a time**; do not start the Alabama run while a chunk or the release is running.

## NOT approved
* Any other state, `all`, a recompute, a relabel, a manifest change or rollout, an image build or deploy, any change to Alabama's schedule, status or switches, a restart, or anything beyond `b31b864`/`af7be51`.

## Stop conditions and rollback
As in `b31b864` (stop and report: revision older than 125; an Alabama run or lock in flight; run fails or writes fewer bills than the baseline; mixed count after the load is not 0: do not repeat the load). Rollback is Ramon's own call and its own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
