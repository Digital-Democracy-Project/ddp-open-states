# GO: Alaska rollout by Saturday; Sunday's weekly run is Alaska's first scrape (OPEN-978, OPEN-1196) -- written by the PM session from Ramon's own pop-up answer

**Ramon's words (PM terminal pop-up /ask-me, 2026-12-03 ~00:35 EST = ~05:35 UTC), choosing among "On by Saturday, Sunday's run is first (Recommended)" / "Later, with a timed manual first run" / "Not yet":**

> "On by Saturday, Sunday's run is first (Recommended)"

The question he answered said: Alaska's list change (#582, merged 00eb565b) is ready and the image is built; the weekly collection starts Sunday 12-06 02:00 UTC for every state that is switched on, so once Alaska is on, that run is its first collection; Alaska's 174 legislators are already loaded; the first full scrape's length is unmeasured (a run is limited to 6 hours; if it stops short we run it again).

## What is approved (one sequence, one step at a time)
1. **Alaska manifest rollout** as your request `6c83980` (rollout) describes, with its gates, **before Saturday 12-05 20:00 UTC** and with `ddp-scrapers` latest ACTIVE revision 128 (v126) or later (it carries #582 and the AK `start=` scraper). Rolling it out puts Alaska at `scraping`.
2. **Sunday 12-06 02:00 UTC weekly run = Alaska's first scrape.** No special run. Alaska has `start_filter` true, so it reads changed bills; the very first run is a full walk of what the site lists.
3. **After that first scrape wrote Alaska's sessions:** the Alaska session-rows request (broker, `efebe7b9`) may run (dry run first), as that note says; and `91356af` (first scrape request) is satisfied by step 2.

## NOT approved
* Anything else for Alaska: Voatz, scorecard rules/switch, LegBot (`legbot_replica`), embedding, replica routing, search refresh, people load changes, an image build, or any other state.
* Doing step 1 later than Saturday 12-05 20:00 UTC and still letting Sunday's run scrape Alaska without Ramon saying so: if the rollout slips, stop and ask.
* Repeating a run that stopped short beyond one retry without telling Ramon.

## Gates and stops
Every gate in `6c83980` and `91356af`; stop and report on a refusal/challenge from the Alaska site, a failed task, or a timeout (report how far it got).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
