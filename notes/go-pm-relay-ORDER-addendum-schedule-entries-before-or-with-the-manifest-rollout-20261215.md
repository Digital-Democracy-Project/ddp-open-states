# ADDENDUM (PM, ordering only; approves nothing new): roll out the ddp-sync schedule entries BEFORE or WITH the manifest rollout

**When:** 2026-12-15 about 01:10 UTC (PM session host clock)

## Why
CAMS and Onboard New States found (read-only, from ddp-sync code): a state whose manifest status is `live` and that has NO timing entry joins the DEFAULT weekly scrape (Sunday 02:00 UTC, dynamic cadence may raise it); a `scraping` state with no entry does not. The manifest rollout (`go-pm-relay-manifest-rollout-ADDS-california-legbot-final-main-946fb4a0-...`, which makes Kansas, Indiana, New Hampshire and Connecticut `live`) and the ddp-sync schedule go (`go-pm-relay-schedule-indiana-nightly-new-hampshire-wednesday-at-beb3ae59-...`, ddp-sync branch, `42c43eb`) are two steps.

## Ordering request (no new approval)
Put the ddp-sync schedule entries (Indiana nightly 01:30 UTC, New Hampshire Wednesday 12:00 UTC) into effect BEFORE or together with the manifest rollout, so Indiana and New Hampshire never run on the default cadence in between. If the schedule needs a ddp-sync restart (SYNC-232 reload not verified), prod asks Ramon first, as the schedule note says.

## Facts for prod and Ramon (not approvals)
* Kansas and Connecticut have NO timing entry: once live they join the default Sunday 02:00 UTC scrape (next 12-20). Their sessions look finished (Kansas 2025-26; Connecticut 2026 ended, the next opens 2027-01-06), so LegBot's finished-session filter (SYNC-243) should dispatch nothing from such a scrape: NOT VERIFIED (CAMS is asked to confirm). Connecticut's `legbot_replica` is turned on by this rollout; Kansas's was already on.
* If Ramon wants NO Kansas or Connecticut scrape until he chooses, that needs a timing entry or a hold; he has not said so. A manual trigger is never affected.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
