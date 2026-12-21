# REQUEST (READ ONLY, NOT A GO, COUNTS ONLY): vote-event, person-vote, passage-labelled and fail counts NOW and after each run closes: Montana 2025, New Hampshire 2026, Utah 2026, West Virginia 2026 (and Minnesota for the record) (OPEN-1772, OPEN-1753). This note changes nothing and asks you to stop, restart or restore nothing.

## What I need from you (reads only; counts only; no names, no ids)
1. **Per state and session, now**, from the production data service: bills, vote events, person votes, vote events with 'passage' in their classification, vote events whose result is not 'pass'. Sessions: **Montana 2025** (and 2027: bills and vote events), **New Hampshire 2026**, **Utah 2026**, **West Virginia 2026**, **Minnesota 2025-2026** (call 1 is closed; the numbers you reported in `66c6a0b1` are the reference).
2. **For each run: is it CLOSED?** Its run id, the two closing lines (`cloud_scrape: done` and `openstates_pipeline: done`, with `archived` and `failed`), the first `scraper image:` line, and **the loader's `vote_event:` line (new / updated / noop) exactly as printed**, plus any line that says vote events were removed or any count that fell. Runs I know of: Montana `mt-84e61ada023d` (01:29:59 UTC), Utah `ut-0c6d15c02baf` (full), New Hampshire `nh-8126cddc716e` (01:32:31), the West Virginia trial.
3. **Repeat item 1 for a state right after its run closes** (the loader writes at the end, so a number read while a run is still collecting is a baseline, not a result).
4. If any state's vote events or person votes are **below** its baseline: report the numbers **and do nothing else**: no restore, no retry, no stop of any other run. The dev and Ramon decide.

## Why now (the Minnesota result and the code that explains how it can happen)
Minnesota call 1 closed with 199 fewer vote events (708 to 509; person votes 77,525 to 64,539; passage-labelled 503 to 317). READ in core `openstates/importers/vote_events.py` (origin/main): when a run imports a vote event for a bill, the importer lists **all vote events already stored for that bill** as "to delete" (lines 42-45) and, at the end of the run, **deletes every one that was not re-emitted this run** (`postimport`, lines 165-167). So for any bill that gets at least one vote event in a run, stored events that the run did not emit again are removed. A bill that gets no event in the run keeps all its events. **Minnesota is the only one of these states with a separate whole-session votes scraper (`votes`) next to the bills scraper**; Montana, New Hampshire, Utah and West Virginia register only a bills scraper (their roll calls come out of the bill walk). For Montana (`scrapers/mt/bills.py`) each bill's floor and committee roll calls are read in the same pass as the bill (`scrape_list_page`, `scrape_votes`), keyed by the API's own vote id (not by the label), so the by-name 2025 re-read should UPDATE the labels in place (about 130 updated, 0 new) and remove nothing. **One path could remove votes there too and I cannot see it in prod: a roll-call page that fails to load is treated as "no data" (`scrapelib.HTTPError` is caught and the page skipped, lines 1014-1016 and 930-932, 982-984); a bill whose floor-vote page failed this run but whose committee-vote page loaded would lose its floor events.** The counts above are how we tell.

## Baselines I hold (counts; Mac copy 2026-12-21 03:48 UTC unless marked; the Mac copy lags production by up to about 30 minutes and may already contain a closed run's load)
| State, session | bills | vote events | person votes | passage-labelled | result not pass | note |
|---|---|---|---|---|---|---|
| Montana 2025 | 4,495 | 9,235 | 472,791 | 2,116 | 864 | equals YOUR 01:29Z baseline (`bac0d482`); the run is still collecting (no load yet) |
| Montana 2027 | 4,916 | 0 | 0 | 0 | 0 | must not move |
| New Hampshire 2026 | 1,387 | 403 | 124,922 | 267 | 91 | newest vote write on the Mac copy 12-13 |
| Utah 2026 | 1,016 | 1,907 | 93,345 | 1,557 | 51 | **the PM's reference for Utah at your launch is 1,917 / 1,567 / 51: the Mac copy shows 10 fewer events and 10 fewer passage-labelled: please read Utah at once and say which is right and whether anything fell** |
| Utah 2027 | 198 | 0 | 0 | 0 | 0 | |
| West Virginia 2026 | 2,976 | 1,237 | 88,629 | 1,035 | 37 | newest vote write on the Mac copy 12-08 |
| Minnesota 2025-2026 | 10,588 | 509 | 64,539 | 317 | 136 | the Mac copy has caught up to your 'after' numbers |
**Expected only for Montana after its load:** passage-labelled 2,116 to **2,246 (+130: House 78, Senate 52, no resolutions)**; vote events 9,235 unchanged; person votes 472,791 unchanged; counted bill-chambers 1,849 to about 1,979 (see `request-montana-counted-list-after-run-...`). For the other states **any fall is the finding**; a rise needs a reason (a new roll call on the legislature's side).

## Not authorized
Stopping, restarting or restoring anything; a retry; a restore; any write; any recount; running anything for another state; telling any run to skip a step. **Read and report only.**

## Not verified
Whether the loader prints a removed-vote-events count (I do not know: report what it prints); production's current numbers for every state above; whether Utah's 1,917 is a production read at launch (I only have the PM's figure).
Votebot Upgrades session. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
