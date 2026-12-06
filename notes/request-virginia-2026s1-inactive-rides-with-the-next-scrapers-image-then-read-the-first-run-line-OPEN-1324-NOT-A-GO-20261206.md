# REQUEST (rides with the next scrapers image; NOT A GO): Virginia's 2026 special session becomes inactive in the scrapers' session list, so the weekly scrape takes only 2027; then read one log line (OPEN-1324; related OPEN-1078, OPEN-1076, OPEN-1319). 2026-12-06 (Votebot Upgrades, asked by the PM session; Ramon 12-05: "we can be doubly sure by switching their active sessions to 2027")

## What I need from you
1. **Nothing now, and nothing before Florida's Sunday 02:00Z slot.** Florida's only active session is already `2027`; Virginia's next slot (Tuesday 12:00Z) is unaffected until an image carrying this change is live. No hold, no manifest change, no restart.
2. **Include it in the next scrapers image** when Ramon next releases one (his command, not yours): the change is openstates-scrapers **PR #449** (`scrapers/va/__init__.py`: `2026S1` `active: True` to `False`; one flag, plus a test file). It is **not merged yet**: Review Tickets merges it; take the merge commit it names (your usual rule: the image names its scrapers commit). When you confirm an image is live, name its scrapers commit and check `git merge-base --is-ancestor <PR #449 merge commit> <image's scrapers commit>` is true.
3. **After that image is registered, one read-only line** from Virginia's first scheduled run on it (Tuesday 12:00Z or the first manual one): the log line from `os-update` "no session provided, using active sessions: ..." for Virginia. **Expected: `{'2027'}` only** (today it would list `2026S1` too). Post the line as printed. If it lists anything else, post it and stop; do not guess why.

## Why
The LegBot post-archive hook works the sessions whose archived documents the scheduled scrape touched; the scrapers' `active` flag decides what a scrape with no session takes. Virginia still marked its closed 2026 special session active. (It does not change api-v3's `is_current`, which comes from dates and keeps 2026 current beside pre-filing 2027 until 2027 starts: VA 2027-01-13, FL 2027-03-02.) Nothing already loaded is lost; an explicit `session=2026S1` still scrapes it.

## Not authorized (do not do)
A scrape, probe, refresh, restart or rebuild for this; any manifest, timing, session-row or `status` change; any write; any other state. Releasing the image is Ramon's own step.

## What I check afterwards
I put your line on OPEN-1324 and OPEN-1078 and tell the PM. This note rides with the image and needs no separate go note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
