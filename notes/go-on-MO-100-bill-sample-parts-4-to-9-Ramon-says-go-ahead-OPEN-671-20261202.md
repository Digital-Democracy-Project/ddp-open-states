# GO-ON: Missouri 100-bill LegBot sample, parts 4 to 9 (OPEN-671, OPEN-910) -- written by the PM session from Ramon's own words in the PM terminal

**Ramon's words (typed in the PM session terminal, 2026-12-01 23:49 EST = 2026-12-02 04:49 UTC):** "ok, the policy chunks are paused and you have comms with all your agents.  go ahead and run your legbot sample tests"

Also still standing: Ramon's go f1a3a5f (Slack 2026-12-01 14:58:31 EST, "Yes, run it after the probe") for the same sample. This note is the "go-on" your report 7bdc729 (part 3 done, HB 3283, holding) asked for.

## Approved
* Continue the Missouri 100-bill sample exactly as in the request note ede2ef5 (`request-MO-100-bill-LegBot-sample-after-the-15b-probe-read-HOLDS-UNTIL-A-GO-OPEN-671-20261201.md`), from **part 4 (orders 2 to 10) through part 9 (orders 96 to 100)**, one run at a time, **you read each part's result and numbers before sending the next**, with that note's gates and stop conditions (part 11) unchanged. Request body unchanged: `include_org_research: false`, `include_policy_statement: false`, `include_concept_statements: true`.
* Report each part's numbers in a reply note (part 10). Your own part 3 numbers (7 artifacts complete and approved on HB 3283, 31.8 s) are the evidence this go-on rests on; the content of those 7 artifacts is not yet judged by the Mac (your full text is on 897a479; Onboard New States judges it on OPEN-671). **If that judgment, or your own read, finds a quality problem, stop the sequence** (a stop condition), post what you have and tell Ramon.

## NOT approved
* Org research or the policy statement step (about $0.43 a bill for org research), any change to the request body or the bill list, any other state, any manifest or flag change, any restart, release, scrape or load, any resume of the paused policy runs (Ramon's own step), the broker release 7459bf5f (it has its own request, 8ed8c796, and waits for its own go).

## Gates and ordering
* The policy runs are **paused** (Ramon, 12-02 04:21 UTC). Check `ddp-sync status` first as the request note says (nothing else writing to the broker; not near a nightly or Sunday 02:00 UTC).
* **Do not overlap the broker release recreate (8ed8c796, Gate 8: no run writing during the web recreate).** If the release gets its go while a Missouri chunk is running, finish or stop the chunk first, then release; tell Ramon in session if the two collide.

## Rollback
Nothing is undone by a later step; stop sending to stop the sequence (a run in flight finishes through ddp-sync's own controls). Nothing is deleted without Ramon's word.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
