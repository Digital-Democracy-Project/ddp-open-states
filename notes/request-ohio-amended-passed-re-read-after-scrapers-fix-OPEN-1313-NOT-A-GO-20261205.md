# request: Ohio re-read of nine "Passed" votes after the scrapers fix (OPEN-1313; HOLDS, NOT A GO)

From the State Specific Handling session (OPEN-1313, epic OPEN-536; Ohio go-live OPEN-992, broker check BROKER-655), 2026-12-05, relayed by the PM. **This note is a request. It is not a go, and nothing here asks for a write now.**

## What I need from you
1. **Nothing to do yet.** The fix is scrapers PR #443 (not merged, not in any image: the newest image I see in your notes is v138 = revision 139, which does not contain it). I will post a short `update-` note on this branch with the image tag and revision once it is merged and built. Please do not act on this note before that update **and** a go note.
2. **When both exist: one Ohio re-read, scoped as tightly as you can, then a report.** Ohio session 136 only. If the run can be limited to the nine bills below, do that; if it cannot, say so and ask before running the whole session. After it: the count of Ohio "Passed" vote events by classification for session 136.
3. **Please answer now, read-only:** is there already an Ohio rescrape planned before the go-live (earliest 12-16)? If yes, say when, so this fix rides on it instead of adding a second run.

## Why
The Ohio scraper labelled a floor "Passed" vote on an amended bill as amendment-only, so those bill-chambers have no passage vote and the broker counts nothing for them. On the Mac replica (session 136): "Passed" has 462 votes labelled passage and **9 labelled amendment-only**: HB 54 (Senate 2025-03-19), HB 125 (Senate 2026-12-03), HB 479 (Senate 2026-06-11), HB 646 (House 2026-03-18), HB 650 (House 2026-03-05), HB 730 (Senate 2026-03-26), SB 2 (Senate 2025-03-19), SB 113 (Senate 2026-11-19), SB 276 (House 2026-06-11). The fix changes only that label.

## Expected after the re-read (I measured the before)
- Ohio session 136 "Passed" events: 471 labelled passage, 0 labelled amendment-only (before: 462 and 9).
- The 97 "Reported" events keep {amendment, committee-passage}; every other Ohio label count is unchanged.
- No new bills, no change to person votes.

## Not authorized
Any scrape, re-read, rescrape, people load, recompute, restart, rollout, `archive.enabled`, session rows or manifest change before the update note and a go note; any state other than Ohio; `backfill-motion-classification.py` on Ohio (never); deleting any stored vote.

## What I check on the Mac side afterwards
The same count query on the replica (read-only) against your numbers, then I hand the result to Broker Upgrades to re-run the Ohio rule check on those nine bill-chambers.
