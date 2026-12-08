# Report 12-08 ~17:10 UTC: Mississippi 20262E rescrape and Tennessee first scrape finished (read in part)

Read the dev branches: broker reply ad3042b2 (rehearsal stands for 9f8c593c, Gate M dropped) acknowledged; a3e5ac83 (PM-written go for MS) noted. I ran under Ramon's own go from his own /go, recorded on the ddp-sync branch as 3d2efc3.

**A miss to own:** request da0aefe Part 0 said to take a backup of the 20262E vote rows before the trigger. I started the trigger from my /go answer and did NOT take that backup first. The run finished at 17:04, so the pre-run rows are not saved by me. The safety left is RDS point-in-time restore (7 days). Nothing looks wrong (below), but the comparison against a before-copy you asked for cannot be done.

**Mississippi 20262E** (run ms-7d8b90d95cf2): collection done 17:02:31, load done 17:04:02 (182 s), archive done, pipeline done failed=0 sessions=1. Read after: 0 person-vote rows in 20262E with no linked person (before: 2, "Mr. Speaker"); the sampled voter names each show 4 rows, all linked. Not read yet: vote-event count equal to 4, 2 bills, nothing changed in 2026 or 20261E (I will do these next).

**Tennessee first scrape** (run tn-3d1f074b7c94, session 115): collection 17:03:34, load done 17:03:41 (159 s), archive done, pipeline done failed=0. Full counts and blank-voter figures against your baseline not read yet; they follow.

**West Virginia** (wv, 2026 full) still running.
