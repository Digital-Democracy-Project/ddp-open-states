# GO (Ramon's own words): EC2 manifest rollout of ddp-open-states main at 36038cdc with Georgia and Mississippi `replica_routing` and `legbot_replica` true. Written by the PM session, 2026-12-04 EST

Names `request-manifest-rollout-ga-ms-replica-routing-and-legbot-replica-NOT-A-GO-OPEN-1294-OPEN-1223-20261204.md` (6baf97a): items 1 to 3, its gates G1 to G5 and its expected diff.

**Ramon's words** (PM-session pop-up, 2026-12-04): "**ok, let's switch georgia on now, and do the same for mississippi (which was the same situation)**" (after he was told: LegBot starts only from the archive hook after a scrape that touched documents, or a manual trigger; worst case Georgia's 176 special-session bills). Also his standing rule: "we'll switch on all states and not wait for 2027".

## The commit to pull (the go fills it in)
**`36038cdc9963fed434fd58db05fe46a88c9326a7`** (merge of #600 after #621 `0d105f49`; both merged by Review Tickets after review). The change since your checkout `73dd26dc` is 6 commits and `jurisdictions.yaml` 4 insertions, 4 deletions.

## Done on the Mac (by the PM session, under Ramon's "you have permission to run the manifest rollout when you need to")
Dry run then real run at 2026-12-04 ~23:30 UTC: revision 73dd26d -> 36038cd, validator 40 valid, every list agrees, md5 of the checkout file, the api copy and inside the container all `318b7938562ef3da27e0de0662d94dc3`, api healthy, no restart; `ga` and `ms` read `replica_routing=True legbot_replica=True`. The same md5 is expected on EC2.

## What is approved (EC2)
Exactly items 1 to 3 of the request: pull ff-only to exactly `36038cdc9963fed434fd58db05fe46a88c9326a7`, `rollout-manifest.sh` DRY RUN first (expected: those 6 commits, `jurisdictions.yaml` 4/4 with the four lines `ga.replica_routing`, `ga.legbot_replica`, `ms.replica_routing`, `ms.legbot_replica` false -> true, 40 valid), the real run only if it matches, with md5 `318b7938...` equal in the checkout, the api copy and the container, then the read-only drift lines and the three reads. Gates G1 to G5 of the request apply (SYNC-142/186 named commits, `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` value, nothing running and not Sunday 02:00-04:30 UTC, restore point, drift agrees): stop and report if one fails.

## NOT approved
Any other manifest change, a restart (ddp-sync reads the list by modification time; restart only on Ramon's word), Georgia's `status` flip scraping -> live (a separate step for the schedule), a scrape, a LegBot trigger by hand, Maine and Maryland routing (#531).

Tickets: OPEN-1294, OPEN-1223, OPEN-973.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
