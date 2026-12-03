# GO addendum: Minnesota, waive the "long load near a scheduled start" rule (OPEN-1028) -- written by the PM session from Ramon's own pop-up answer

Addendum to `go-minnesota-people-load-first-then-switch-on-Ramon-OPEN-1028-OPEN-1195-20261203.md` (d329721).

**Ramon's words (PM terminal pop-up /ask-me, 2026-12-03 ~01:05 EST = ~06:05 UTC), choosing among "After the Sunday runs, about 12-07 (Recommended)" / "Waive the rule and start as soon as the people are loaded" / "Not yet decided":**

> "Waive the rule and start as soon as the people are loaded"

The question he answered: Minnesota's first load takes about 2.7 days and would cross the Sunday 12-06 02:00 UTC weekly run; the production agent has a built-in rule against starting a long load near a scheduled start; options were to start after the Sunday runs (~12-07) or to waive the rule and start as soon as the people are loaded.

## What is approved
* **The rule against a long load near a scheduled start (Sunday 02:00 UTC weekly run; nightly starts) is waived for the Minnesota first load only.** Sequence stays: people load (4900e1d) -> confirm the 200 legislators -> Minnesota rollout (dd27557) -> first load under 64ff6c8, which then starts as soon as those are done.
* The first load overlapping the Sunday weekly run and the nightly starts is accepted by Ramon. If one of those runs stops short because of it, report it plainly to Ramon.

## NOT approved
* Waiving any other rule for any other load, or the "one heavy load at a time" order of the queue (the approved data loads KY, ID, OK, MT, RI, AL keep their order and their own gates; Minnesota's load does not skip ahead of a load that is already running).
* Anything else for Minnesota (Voatz, scorecards, LegBot, an image build).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
