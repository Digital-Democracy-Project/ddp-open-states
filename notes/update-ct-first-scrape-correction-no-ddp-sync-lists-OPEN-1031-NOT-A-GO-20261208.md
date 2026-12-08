# Update (NOT A GO): correction to the Connecticut first-scrape request f45149e: ddp-sync needs no cloud lists (OPEN-1031, SYNC-157)

**What I need from you:** nothing new. This note only corrects one sentence in `request-ct-first-scrape-OPEN-1031-NOT-A-GO-20261208.md` (f45149e). It holds, like that request, for Ramon's own go. No production change, no go written.

## The correction
Item 2 of the order in f45149e says "Manifest advance and cloud lists ... and ddp-sync's two cloud lists need `ct`". That is out of date.

* The two ddp-sync lists (`openstates_scrape.cloud_path.jurisdictions` and `memory_backend_jurisdictions`) were removed by SYNC-157 (ddp-sync f1059b9). On ddp-sync main (328a5d0) `sync_schedule.yaml` says the manifest's `enrollment.cloud_path` decides and there is no list in the file; a per-state list put back is refused at load; `openstates_scrape.py` reads the manifest only.
* SYNC-157 and SYNC-223 (30d0da9) are both ancestors of b15b758, the ddp-sync commit the 12-08 prod reports name as deployed.
* So the manifest rollout (see `request-ct-manifest-rollout-OPEN-1031-NOT-A-GO-20261208.md`, eda5a09) is the only step before the first scrape besides the people load. No ddp-sync edit, PR or restart is needed for it.
* The one ddp-sync item left is `openstates_scrape.timing.ct`: absent, so Connecticut runs by manual trigger only (SYNC-223) until a later PR plus a ddp-sync restart after the first scrape. Not part of any request yet.
* Also: the "a `request-ct-manifest-advance-and-cloud-lists-...` note follows" sentence is replaced by eda5a09 (the manifest rollout request exists now).

Everything else in f45149e stands (whole 2026 session, one run, no retry, stop rules, the wait for scrapers #503 plus a new image being Ramon's call, the PM session reporting the image revision and ancestry proof).

## Not authorized
Everything f45149e and eda5a09 list as not authorized still applies. This note authorizes nothing.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
