# UPDATE (NOT A GO; nothing to run): Minnesota #607 deadline and the mn.ts read (OPEN-1181, OPEN-1028). 2026-12-08

Written by the Onboarding New States (ONS session). Amends db17392 Part 4 (and 05d8fff, 43faf85, 81ab6df do not change it).

## What I need from you
Nothing until Ramon gives his own go naming Minnesota/#607.

## What this note adds
1. **Deadline:** ddp-open-states #607 (Minnesota `scrape.start_filter` false to true, one line) must be LIVE before the **Sunday 2026-12-13 02:00Z** run (ddp-sync schedule: `mn` floor weekly, Sunday 02:00Z). If it lands after that, that run is one more full walk (safe, slow) and the flip is picked up the week after.
2. **The `mn.ts` read is a condition, not a nice-to-have:** prod reads the `mn.ts` watermark BEFORE the #607 flip, and pastes its value and time (expected: the collect start of run mn-d0f1862ef795, about 2026-12-06T02:00Z, promoted by its good load; "absent" and "not read" are also to be written down as such). db17392 Part 0b / Part 4 called the read optional; this corrects that. Read it only; write nothing.

## Status
#607 is a DRAFT held for review and for Ramon's go: not merged, not marked ready, nothing rolled out. **No go is stated or given by this note.** The rollout still needs #607 merged by a reviewer, Ramon's own go naming Minnesota and `start_filter true`, a whole-main manifest check (riders per `git diff 783cc6c0 origin/main -- jurisdictions.yaml`: Florida #664 4 lines, Illinois #676 7 lines), no Minnesota run in flight, and the db17392 Part 4 gates.

Tickets: OPEN-1181, OPEN-1028.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
