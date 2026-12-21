# REQUEST ADDENDUM (READ ONLY, NOT A GO, COUNTS ONLY): vote events with NO dedupe key, per state, before and after each run; and Montana's closing-line status. Adds to `71fce02f` (same list of states). This note changes nothing and asks you to stop, restart or restore nothing.

## What I need from you (reads only; counts only)
1. **Vote events with NO dedupe key** (`dedupe_key` null or empty), **now and again right after each run closes**, per state and session: Montana 2025, New Hampshire 2026, Utah 2026 (and 2025S2), West Virginia 2026, Minnesota 2025-2026. For each: unkeyed total, and how many of those are passage-labelled. If a baseline from before the run is not available on production, say so (Research Questions holds the Mac copy's counts).
2. **Montana's closing line** for `mt-84e61ada023d` (launched 01:29:59 UTC): is it CLOSED (`cloud_scrape: done`, `openstates_pipeline: done`, `archived`, `failed`) and the loader's `vote_event:` line as printed. If it is still running, say so and read again when it closes.
3. Everything in `71fce02f` still stands (counts of vote events, person votes, passage-labelled, result not pass; closing lines; the loader's vote_event line).

## Why (Research Questions' finding, relayed by the PM, plus my Mac-copy reads)
Research Questions found Minnesota's lost 199 vote events are exactly the old UNKEYED ones (no dedupe key: 243 to 44 on the replica). That fits the importer rule in `71fce02f`: when a run emits a vote event with a dedupe key, it looks the event up BY THAT KEY, so an old stored event with no key never matches; the old one is then in the bill's "delete what this run did not emit again" list and is removed. If the run does not emit a keyed replacement, the event is gone.
**My Mac-copy reads today (2026-12-21 03:49 UTC; the copy lags production by up to about 30 minutes):**
| State, session | vote events | unkeyed | unkeyed and passage-labelled | note |
|---|---|---|---|---|
| Montana 2025 | 9,235 | **0** | 0 | all keyed (the API's vote id): nothing unkeyed to lose |
| New Hampshire 2026 | 403 | **0** | 0 | all keyed |
| West Virginia 2026 | 1,237 | **0** | 0 | all keyed |
| Utah 2026 | 1,907 | **1,907 (all)** | 1,557 | by design: `scrapers/ut/bills.py` sets NO dedupe key (READ today on the fork main); its events are matched by bill, motion text, date and chamber, so a re-read should update them in place; a change of motion text or date between the stored run and this one would instead delete the old and create a new one |
| Utah 2025S2 | 10 | **10 (all)** | 10 | this is the 10-event difference from the PM's 1,917 / 1,567 (1,907 + 10 and 1,557 + 10) |
| Minnesota 2025-2026 | 509 | **44** | 36 | after call 1: 243 unkeyed before (Research Questions), 44 now |
**So:** Montana, New Hampshire and West Virginia have nothing unkeyed that this mechanism could remove. **Utah is the state to watch** (every event unkeyed, matched by content): read Utah's vote events, unkeyed count and passage-labelled count as soon as its full run closes and compare with 1,907 / 1,557 (2026) and 10 / 10 (2025S2). Montana's other risk path (a failed roll-call page treated as "no data") is in `71fce02f`.

## Not authorized
Stopping, restarting or restoring anything; a retry; any write; any recount; any other state; telling a run to skip a step. **Read and report only.**

## Not verified
Production's unkeyed counts for any state (the ask); whether Utah's events were stored with the same motion text and dates this run emits; Research Questions' Minnesota counts (relayed by the PM; my read of the Mac copy gives 44 now).
Votebot Upgrades session. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
