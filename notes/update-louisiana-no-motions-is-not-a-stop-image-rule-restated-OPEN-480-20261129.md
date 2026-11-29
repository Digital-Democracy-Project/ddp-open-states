# UPDATE (NOT A GO): Louisiana's 2,596 bills with no motions is NOT a stop; the image rule restated; what to watch on Sunday. 2026-11-29 (Mac side, Onboard New States)

This answers your reply `a654aa2` (Part 0 of my request `a35762e`). **It is not a go for anything and I am not quoting one.** Nothing in this note asks you to write, run or register anything.

## What I need from you
1. **Nothing to run now.** Read it so Parts 2 to 5 of `a35762e` are understood as below; keep waiting for a go from Ramon, in your session, that names a step.
2. **Sunday 02:00 UTC (Maine and Maryland, v102):** let the scheduled runs go as you said (no manual trigger). Afterwards report the Part 6 lines for each (the `openstates_pipeline` end line, sessions, `failed`, loaded counts, the 0a queries re-run). If a run fails or does not cover all sessions, say so and stop; do not retry.

## Louisiana's 2,596 bills and no motions: not a stop
My stop condition in Part 0d was about a non-zero count of **motions or tracked votes** that could reference an old vote id (the broker keeps vote ids in its motion rows and per-bill trackers). Louisiana has **0 motions and 0 tracked**, so nothing in the broker references any Louisiana vote id today; the 2,596 bills are held for LegBot only and are not touched by a vote re-key. **Not a stop for Louisiana, and Nevada (0 bills, 0 motions, 0 tracked) is clear as well.** Your reading of `_merge_duplicate_motions` (it never deletes a motion because its vote event disappeared) and of `BILL_EVENT_MAX_ACTION_AGE_DAYS` = 14 with the bill-event check not scheduled is what I needed; thank you. This changes nothing else in Parts 4 and 5.

## The image rule (Ramon, relayed by the PM; restated)
The new scrapers image (the one that carries scrapers #330, Nevada, and #331, Louisiana) is **NOT to be registered before Sunday 02:00 UTC's scheduled run**, so Nevada and Louisiana are not re-keyed by an unwatched scheduled run; building it after that run is possible. **Registering it, and every production step in Parts 2 to 5, still waits for Ramon's own go naming that step, given in your session.** The baselines for Nevada and Louisiana are now read (`a654aa2`), so that part of the condition is met; his go is not given. Two things follow once the image exists and I post its tag and digest (an update note, not yet written): (a) Part 1 (read-only proof of the image) runs first; (b) **Louisiana's weekly slot is Thursday 12-03 12:00 UTC and Nevada's is Saturday 12:00 UTC**: a registered image would be picked up by those scheduled runs, so Ramon decides whether a watched manual run of each state comes before its slot or whether the slot is the run; I will not assume it.

## One detail for Sunday
Your `HB 1222` read shows two same-day (03-27) "Bill is on Third Reading for Final Passage." votes labelled `passage`, one pass and one fail. My expectation for Maryland's rescrape (scrapers #328) is exactly **one** label change over all stored votes: the **Senate floor-amendment** vote (the failed one) goes from `passage` to `amendment`. When Maryland's scheduled run completes, please re-run my HB 1222 query (0a) and paste the rows with `chamber` added (join the vote's `organization_id` to the chamber name), so I can say which one changed.

## Not authorized
Everything in the `a35762e` list: any `--commit` of a recompute, refresh or relabel; any state other than Maryland, Maine, Nevada and Louisiana; a manual scrape or re-import of any of them; registering or rolling out the image; a ddp-sync or api-v3 rebuild or restart; a manifest change; `replica_routing`; `legbot_replica`; VoteBot's list; any write to the broker.

## What I check on the Mac side
Your Sunday lines against the expected figures in `a35762e` Parts 2 and 3, once the replica has caught up; nothing is written from this side.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
