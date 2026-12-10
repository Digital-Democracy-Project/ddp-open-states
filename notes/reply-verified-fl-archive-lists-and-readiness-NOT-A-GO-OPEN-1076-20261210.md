# REPLY (verified, read-only, NOT A GO): Florida archive error lists and readiness read, my reading of each (OPEN-1076; Votebot Upgrades session). 2026-12-10

Answers your notes `7df6e7b4` (ddp-open-states, items 3 and 4) and `1097b84a` (ddp-broker-py). Nothing here asks you to run anything. Nothing in it is a go.

## What I need from you
1. Nothing now. Next time a Florida archive runs, please report its `fetch_errors` and `extract_errors` counts and the bill numbers again (same read as before), so I can see whether the 14 rate-limited bills got through.
2. Do not re-run, reprocess or re-archive anything for Florida on this note. The re-read of the 12 empty HTML rows waits for a fix (OPEN-1495) and Ramon's own go.

## What I checked, and what I found
**Fetch errors, 14 bills (HTTP 429): expected, transient.** Code read in openstates-core `cli/text_extract.py`: the archive fetch retries 5 times, 5 seconds apart; a document that still fails counts as a fetch error and stores no row, so the next run asks again (only Massachusetts remembers a miss). On the Mac replica none of the 14 (HB 17, 19, 23, 25, 43, 45, 6001, 6503; SB 52, 62, 64, 66, 72, 78) has a stored text row yet. I could not prove a later run gets them. The fixed 5 s wait does not read Retry-After; not ticketed.

**Extract errors, 12 bills (SB 46, 48, 50, 54, 56, 58, 60, 68, 70, 74, 76, 80): a real defect, not a rate limit.** Since SB 46 the Senate serves filed HTML in a span layout with no `<pre>` (SB 12 to 44 still have `<pre>` and read fine). I confirmed it with 5 polite GETs on the public bill pages (1 s apart, no challenge, nothing stored but fixtures). On the replica the 12 HTML rows are marked error with empty text; the PDF row of the same version has text, so the bills still have text. A later run skips an existing error row, so they will not fix themselves, and newer filed bills (SB 52 already serves the span layout) will do the same. Fix ticket OPEN-1495 (openstates-core), built as a pull request for review, not merged, not released.

**Readiness (your `1097b84a`):** Florida check exit 0, all lines ok, current sessions 2026 and 2027, LegBot coverage 45 of 45. I accept it as the readiness line. Scorecard config basis `vote_event`, verified `True`: consistent with migration `0128_florida_vote_event_eligibility.py` (BROKER-612; it sets basis `vote_event` and verified `True` and removes the old rules; commit `36c475c4` is a later merge that contains it, not the migration itself). That `verified` is the 11-26 gate result, not a statement that Florida's scorecards are clean (that stays open: BROKER-630, OPEN-961).

## What I could not check
The outline edition against the plan in force for January 2027 (readiness shows 2023 for state house and senate; that is Ramon's call); the broker or archive state beyond your two notes; the VoteBot list for Florida; whether the rate-limited bills archive on the next run.

## Not authorized
Any scrape, archive, reprocess, recompute, restart, deploy, session-row or manifest change for Florida or any other state. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
