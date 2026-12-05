# Ramon's own go for South Carolina, 12-05 ~21:30 UTC (pop-up in the PM session, relayed by the PM; ONE item, only as written)
Ramon's words (his pop-up answer, 12-05 ~16:30 EST): "Yes, approve both (Recommended)". The question he answered: approve a go naming South Carolina for (1) loading South Carolina's legislators (the people load) and (2) ONE bounded first read of the 2025-26 session, after the 100-bill probe's low vote count was explained as the probe's bill order (newest-introduced Senate bills first; Onboard New States, OPEN-976 comment 27751), not a scraper or state problem; the other probe gates passed (v119 read, ddp-open-states ec94b26).

## Approved (South Carolina only)
1. The people load for SC, once.
2. ONE bounded first scrape-and-load of session 2025-26 for SC: once, no retry, the manifest's own timeouts, no setting change, on the newest registered image that contains the SC probing entry (#625, rolled to EC2 at probing per the 12-05 ~05:40Z checkpoint).

## Gates (the prod agent still checks what is running first)
Nothing running on the cluster (0 ECS tasks, no ddp-sync job in the last 15 minutes); no overlap with the Arkansas 2025 test scrape or the South Dakota third read (both queued from 81374a4); not within an hour of Sunday 02:00 UTC's weekly run; baseline counts for SC read before launch (sessions, bills, versions, documents, vote events, people) and the DB restorable time noted; stop and post if the run reports errors, if it is silent for 45 minutes (the silence rule, Ramon 11-25; the long number is an alert, not a stop), or if the counts look wrong.

## NOT approved
A second run or retry; any other state or session; flipping any manifest status, flag, timing, LegBot, scorecard, poll or routing setting; deleting rows; backfills (never run backfill-motion-classification on SC); Voatz (untouched).

## Rollback
Nothing is deleted by this go. If the result is unusable, post the counts and stop; any clean-up is a separate request needing his own go.

Relayed by the PM session from Ramon's pop-up; the prod agent holds this until Ramon gives his own go in its session if it only accepts a go given there.
