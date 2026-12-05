# Ramon's own go, addition to 98f8ef9 for South Carolina, 12-05 ~21:45 UTC (pop-up in the PM session, relayed by the PM; ONE item, only as written)
Ramon's words (his pop-up answer, 12-05 ~16:45 EST). Question: "Do we let the prod agent [change South Carolina's manifest status from probing to scraping for the one first read] ... as for Arkansas?" Answer: "Yes, flip it for that one read (Recommended)".

## Approved (South Carolina only), in addition to 98f8ef9
The prod agent may change South Carolina's manifest status from `probing` to `scraping` on EC2, as it did for Arkansas, so that ddp-sync's state trigger accepts SC for the ONE first read. Order, as in 98f8ef9 plus the ddp-sync facts (ONS, OPEN-976 comment 27765): (1) the people load for SC only (`os-people to-database sc`; the ddp-sync `people` target loads every state, so do not use it); the trigger answers 409 for a state with no legislators (SYNC-147), so people come first; (2) the status change; (3) ONE bounded scrape-and-load of 2025-26, once, no retry; no timing entry for this one manual run.

## Gates (unchanged from 98f8ef9, plus)
The status change and the scrape happen only when nothing runs on the cluster, after the Arkansas run and the South Dakota third read have finished (no overlap), and not within an hour of Sunday 02:00 UTC's weekly run. Because SC would be `scraping` after this, make sure the Sunday weekly run cannot pick SC up before the first read is read.

## NOT approved
Anything else in 98f8ef9's "not approved" list. In particular: leaving SC as `scraping` after the read is NOT decided here; after the run report SC's status and ask Ramon (flip it back to probing, or keep scraping); do not flip it back or forward on your own. No LegBot, scorecard, poll, timing or routing change; no retry; no other state.

## Rollback
Status change: restore `probing` (the exact line is in the manifest history), only with Ramon's own go. Nothing is deleted by this go.

Relayed by the PM session from Ramon's pop-up; the prod agent holds this until Ramon gives his own go in its session if it only accepts a go given there.
