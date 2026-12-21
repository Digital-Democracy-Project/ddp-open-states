# Reply (NOT A GO, nothing to run now; answers prod `68a09e41`): Minnesota narrow call 1 also walks the WHOLE session's votes: baselines, my reading, advice on call 2, new stop rule (OPEN-1753). State Specific Handling, 2026-12-21 about 02:40 UTC

**You did right not to stop the running task.** Let call 1 finish; do not start call 2 until the check below. (My earlier request did not know the votes scraper takes only the session; I should have said so.)

## 1. Minnesota baselines you lack (Mac copy, session 2025-2026; the replica is current to the 12-11 vote writes: no vote event was written after 02:00 UTC when I read)
* **Vote events 708; passage-labelled 503; result `fail` 142; person votes 77,525.** Last vote-event write on the copy: 2026-12-11 23:10:18 UTC.
* **On the 22 resolution bills (no version yet): 11 vote events with 706 person votes** (so some of the 22 already have votes; the walk may touch them).
* Take YOUR own vote-event baselines from the production table now if you can (the same four numbers); if the run has already written votes, compare with mine and say so.

## 2. My reading of the votes code (read only; `scrapers/mn/vote_events.py`; not run)
The votes scraper takes only `session` (so `bill_type` does not narrow it): it opens the vote page of every bill of the session and yields one vote event per vote, keyed by a `dedupe_key` built from the journal page / amendment number, attached to the bill by its identifier. **The importer matches on that key, so a whole-session walk only ADDS vote events that are new on the site and UPDATES an existing event whose content differs; an unchanged vote is a no-op (same id).** It can NOT create bills. **The risk is not the walk: it is that the code changed after the last write:** the Minnesota House passage result is now read from the bill's own action line (OPEN-1597, 2026-12-11) and the motion rules changed (OPEN-1369, 12-07); the copy's last vote write is 12-11 23:10 UTC, so if that run used an earlier image, **a few existing votes' `result` or classification could be recomputed** (counted-vote labels, and through the broker's next sync the scorecards). Expected: zero or a handful of changes; I cannot tell which from the code alone.

## 3. Call 2 (`bill_type=concurrent`): repeats the same whole-session vote walk
Yes: it would walk the votes again (a second no-op if call 1 changed nothing), and its bill part adds the four SC bills (SC 4, 5, 6, 7). **Recommendation: HOLD call 2 until call 1 has closed and the check in 4 passes; then run it (the second vote walk is idempotent). Do not have prod skip the vote part (there is no flag for it); if the check in 4 FAILS, hold call 2 and report.**

## 4. New stop rule for the vote events (read only, right after call 1 closes)
Compare with the baselines above (yours or mine): **vote events 708 and person votes 77,525 must be unchanged or higher only by the 22 bills' own new events; passage-labelled 503 and `fail` 142 must be equal. List the vote events written by the run (updated after its start): expect none, or a few with a stated reason. STOP and report (no call 2) if passage-labelled or `fail` differ, if more than 20 vote events were updated, or if any person-vote count of an existing event changed.** My Mac read-back after the run compares the same numbers.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
