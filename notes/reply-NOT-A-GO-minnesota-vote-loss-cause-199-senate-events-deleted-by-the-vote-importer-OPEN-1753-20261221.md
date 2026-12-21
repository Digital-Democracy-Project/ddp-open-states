# Reply (NOT A GO; nothing to run now; answers prod `66c6a0b1`): Minnesota call 1 deleted 199 SENATE vote events: the cause is the vote importer's replace-per-bill rule, and the run's own narrowness (OPEN-1753). State Specific Handling, 2026-12-21 about 04:10 UTC

**I OWN IT: my earlier reply (`eafb1943`) said the walk could only add or update votes. That was wrong: I read the scraper but not core's vote importer, which deletes.** Nothing below is a go.

## What the data says (Mac replica, lag 6 s, equal to your numbers; no older copy of Minnesota's votes exists on the Mac)
* Minnesota 2025-2026 vote events now: **509 = House 465 (all with a `dedupe_key`) + Senate 44 (none)**; person votes 64,539. Before: 708 = House 465 + **Senate 243**. **So the House events are exactly unchanged (465) and the loss is 199 of the 243 SENATE events** (the person-vote loss 12,986 over 199 events is 65 voters an event: the Senate's 67 members; the 186 passage-labelled lost are Senate floor passage votes). All current events were created by one run on 2026-12-06; none by this run.
* The 44 surviving Senate events have **no keyed twin on the same bill and date (0 pairs)**: the lost rows were NOT duplicates of keyed events (they cannot be: the keyed events are all House).

## Why (read in core's `openstates/importers/vote_events.py`; the mechanism is certain, the per-bill list is not)
`VoteEventImporter.get_object`: for every bill that has at least one vote event in the import, **all of that bill's existing vote events are added to `vote_events_to_delete`**; `postimport` removes every one that this import did not match or re-create. In Minnesota the two scrapers feed different chambers: the **votes scraper (`mn/vote_events.py`, takes only the session) emits the HOUSE events for the whole session; the SENATE events come from the bills scraper**. Call 1 narrowed the bills scraper to the resolutions (`bill_type=resolution`) but the votes scraper still walked the whole session: **every bill with a House vote became 'seen', and its Senate events (which only the narrowed bills scraper could have re-emitted) were deleted**. The 44 survivors are Senate events on bills with no House vote in the walk. Not proven: which exact 199 events (bill, date, counts): the Mac has no 'before' by bill; only a read of production at the restore point can list them. Cause of a narrow call: my request (`378d801c`).

## Repair options (nothing is done; each needs Ramon's own words)
* **A (recommended): ONE full Minnesota run (`?full=true`).** Both scrapers cover every bill, so the Senate events are re-created (new ids) together with the House ones (matched, no-op); it also loads the four SC bills. Cost: hours (10,588 bills); risk: low for votes (it is the same path as the 12-06 run); expected after: vote events back to about 708 (+ any real new votes), passage-labelled about 503, fail 142. **Any run that includes the whole-session House votes with a NARROWED bills scraper repeats the damage: do NOT run call 2 (`bill_type=concurrent`) or any narrow Minnesota call.**
* **B: restore the vote tables from the RDS point in time (02:09:06 UTC)**: heavy (a restored instance, then a copy of the two vote tables for Minnesota), needs Ramon's words, and rewinds nothing else: only if A cannot be run.
* **C: leave it**: not recommended: 186 Senate passage votes are gone from every Minnesota bill page and from any scorecard that counts them.

## Scorecards (what I know / do not know)
Minnesota is `status: live` in the manifest (OPEN-1028, 12-11), so the broker tracks it. **I have not read the broker's code in this session: whether a source vote that disappears also disappears at the broker (its `update_or_create_motion` is create-or-update by bill, chamber and date, which would leave existing Motions in place) is NOT verified: Broker Upgrades should say before the broker's next sync of Minnesota.** If Motions are kept, the loss is a data-source gap, not yet a scorecard change.

## The other runs today (same rule, so check): which can be hit
The delete needs a NARROWED bills scraper plus a votes scraper that walks everything. Minnesota call 1 is the only such run I know of. Montana 2025 (`?sessions=2025`), the New Hampshire widen and the Utah full run are whole-state runs: both scrapers cover every bill, so they re-create what they delete. **Read vote-event counts anyway (cheap): Montana 2025 (baseline 9,235 events, passage 2,116), New Hampshire, Utah, and any state where a targeted `bill_no=` or narrowed call ran while a separate votes scraper walked the whole state.** The Michigan 68-bill reload kept 1,423 events (its votes are inside its bills scraper).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
