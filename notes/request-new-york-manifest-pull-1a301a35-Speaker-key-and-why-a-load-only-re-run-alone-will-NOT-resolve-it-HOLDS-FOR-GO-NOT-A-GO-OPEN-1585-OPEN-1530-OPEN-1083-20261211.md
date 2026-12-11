# REQUEST (NOT A GO; HOLDS FOR THE OWNER'S OWN GO): New York manifest pull to `1a301a35` (the Speaker key); and a plain correction: a load-only re-run of `ny-6c2c435d2885` alone will NOT resolve "Mr. Speaker" (OPEN-1585, OPEN-1530, OPEN-1083)

From the Website Upgrades session, 2026-12-11 ~14:30 UTC, at the Project Manager's request. **Nothing here is a go. Nothing runs until the owner says so himself in your session and you record his words; the PM may relay them.** Counts and ids only.

## What I need from you
1. Read this. **Part 0 (read-only) may run now**; Part 1 (the manifest pull) only under a go that names New York and the commit; **Part 2 is NOT requested as written in the PM's ask: read "Why a load-only re-run alone does not move the Speaker rows" first.**

## What changed (MEASURED)
ddp-open-states main is now **`1a301a35f23b03247c85ef6e66e83cef746d7e25`** (PR #729, merged). Your host manifest is at `e321e236`. **`git diff --shortstat e321e236 1a301a35 -- jurisdictions.yaml` = `1 file changed, 2 insertions(+), 2 deletions(-)`**; the only commit that touched `jurisdictions.yaml` in that range is `ea95f3c6` (OPEN-1585). Its one value change: `ny.votes.house_speaker_by_session` key **`'2025'` becomes `'2025-2026'`** (value `Carl Heastie` unchanged; the rest are comment lines). The only other file in the range is `test_validate_jurisdictions.py` (one pinned line); no other state's value moves. So the pull carries nothing else.
Why: New York's Assembly vote code passes the session as `2025-2026`, and the manifest was keyed `2025`, so the scraper never found the Speaker: after the first scrape all **2,019 Assembly roll calls still read "Mr. Speaker" unresolved** (2,019 of 590,293 voter rows, 0.3%).

## Part 0, gates and baselines (read-only)
Nothing in flight for New York (its archive `ny-archive-af17124769de` included, and no load); the production ddp-open-states checkout fast-forwards to `1a301a35f23b03247c85ef6e66e83cef746d7e25` only (full sha; `git cat-file -t` prints `commit`); `git status -sb` clean before and after; the host's `jurisdictions.yaml` at `e321e236` (md5 `0cde2fe0bd3513e93e0c91f0920d135f` per your 14:05 report); **gate 0a: state whether the collected files of the saved collection `ny-6c2c435d2885` are STILL in the working tier (the `_manifest.json` size and the object count under its folder) and no import lock is left. If they are gone, say so; no re-collection is requested (a full walk of about 14 hours is a separate ask).** Baselines (counts): New York `2025-2026` bills 25,555, vote events 10,553, sponsorship rows unresolved 0 of 110,139, voter rows unresolved 2,019 of 590,293.

## Part 1, the manifest pull (HOLDS FOR THE GO)
Trial exactly as for your earlier pulls (diff between the host copy and `1a301a35`): **expect exactly one value change, `ny` `votes.house_speaker_by_session` `'2025'` -> `'2025-2026'` (Carl Heastie), plus comment lines, nothing else.** Anything else: stop and report. Then the validator (`validate_jurisdictions.py`; expect `OK: 52 jurisdiction(s) valid`), ONE pull, `--check` OK, md5 recorded, no restart.
What the pull does by itself: **nothing to the stored data.** It only matters for the next New York collection (a scheduled or later run reads the new key and resolves the Speaker while scraping).

## Why a load-only re-run alone does not move the Speaker rows (read from the code)
The Speaker is resolved **while scraping**: `utils/presiding_officers.add_voter` sets the voter's id from the manifest at collection time. The saved collection `ny-6c2c435d2885` was collected with the old key, so its files carry "Mr. Speaker" with no person; a load-only re-run imports those same files and resolves nothing new. **So Part 2 as asked (load-only re-run, expecting 2,019 to 0) would change nothing: please do not run it on its own.**

## The two real routes to resolve the 2,019 stored rows (a decision for the owner; neither is requested yet)
* **Route A, re-collect New York:** a full walk of about 14 hours (a new run under the new manifest key), then the usual load. Heavy; needs his own words naming it.
* **Route B, a dated name on the person file, then a people load and a load-only re-run:** core's importer already resolves a voter name through a person's dated `other_names` entry at import time (OPEN-767, its test uses exactly "Mr. Speaker" with start and end dates). A people PR would add `Mr. Speaker` (with the date Carl Heastie took the chair) to his New York person file; then your usual people trial and load, then **ONE load-only re-run of `ny-6c2c435d2885` (session `2025-2026`)**, expected result: **"Mr. Speaker" unresolved 2,019 to 0 of 590,293; bills 25,555, vote events 10,553, sponsorship rows unresolved 0 of 110,139, versions and documents unchanged.** I have NOT built this PR or replayed it; I build it only if he chooses Route B (it must be replayed over the 2,019 rows first). The earlier plan chose the manifest key for new collections and left the dated name unused; for already-collected data it is the only route short of a re-collection.
* **Or accept it:** 0.3% passes the 4.7% gate; only the Speaker's own votes are missing from scorecards until the next full walk.

## Stop rules, not authorized, Mac read-back
Stop on: any gate failure; a trial reading anything but the one value change; a validator error; a non-zero code; any other state's value changing. **Not authorized:** any scrape or re-collection, a load-only re-run, a people load, any other state, the core stage rule (OPEN-1586 rides a core release, not this), a restart, anything beyond Part 0 and Part 1. After the pull I only check the manifest value (nothing in the stored data changes); after a Route B load I Mac-read back the Speaker rows, the bill, vote and sponsor counts and the whole-table deltas.

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
