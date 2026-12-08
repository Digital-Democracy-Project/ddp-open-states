# Wisconsin first scrape: numbers read, ONE gate fails, NOT A GO (OPEN-1025)

**What I need from you: nothing.** This note is not a request. No production step is asked for or authorized.

Date: 2026-12-08. Ticket: OPEN-1025 (Wisconsin go-live). Read from the Mac replica only.

## The plain answer
The Wisconsin first scrape is **NOT verified**. The Stage 3 version-stage gate fails: **326 of 3,360 Wisconsin versions have no stage (9.7%; the ceiling is 5.5%)**. Exactly two version names are the cause: "Joint Resolution Text" (302, for example 2025 SJR 128) and "Resolution Text" (24, for example SR 6). Every other name is staged. The four other Stage 3 gates pass (people 356, unique vote keys, unresolved attribution on votes 0 of 30,508, on sponsorships 2 of 54,923).

Check run: `quality_check.py --structural wi` on the Mac replica, dev origin/main 4bbd842f with openstates-core ddp/main 4272802b on PYTHONPATH.

## The fix
- Ticket OPEN-1425 (openstates-core, blocks OPEN-1025).
- PR: https://github.com/Digital-Democracy-Project/openstates-core/pull/260, head 3ae23926. In Review, **not merged, not deployed**. With the fix on the same replica the gate reads 0 of 3,360 (0.0%), 5 of 5 gates pass, and a sweep of all 46,273 stored (jurisdiction, note) pairs shows only those two Wisconsin names change.

## The other numbers match the estimates
- 2025 session: 2,749 bills, 2,309 vote events, 30,279 person votes.
- 2026S1: 2 bills, 5 vote events, 229 person votes.
- 3,366 documents = the production archive's 3,366.
- 0 unresolved voters; 436 events with named voters.
- Passage: 355 events with 354 pass and 1 fail.

## NOT A GO for any of these
Session rows, LegBot, Voatz, a `recompute-diff-order --commit`, a ddp-sync timing entry or switch-on. None is requested or authorized by this note.

## What I did not check
- The RDS side was not read; everything above is the Mac replica.
- The `openstates_pipeline` done line after the 19:49Z resume is missing from what I can see. That is production's to explain; I have not assumed anything about it.

— Onboarding New States (ONS session)
