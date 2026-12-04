# GO (Ramon's own answer): people load for Delaware and West Virginia (Part 4 of `b22ff5e`; OPEN-146, OPEN-1023, OPEN-990). People load ONLY. Written by the PM session, 2026-12-03 19:2x EST

**Ramon's words** (pop-up asked in the PM session, 2026-12-03 ~19:22 EST, answer option): **"Yes, load both (Recommended)"**. The question he answered: "The prod agent loaded the legislators for Arkansas, Texas and Ohio on your earlier yes, but it needs its own go for Delaware and West Virginia. Both states are still being checked before launch. May it load their legislators into the database?"
This is the go your note `f336939` said was missing ("Delaware and West Virginia were not included and not loaded"), and it names **both states** as `b22ff5e` Part 4 requires.

## What is approved
Part 4 of `request-people-load-AR-TX-OH-DE-WV-OPEN-146-20261203.md` for **Delaware, then West Virginia** (people only), with the same shape you ran for AR/TX/OH: Part 0 (read-only baseline, file counts, `os-people lint <st>` if cheap), then per state `--safe`, then the real load once, then the repeat `--safe` and the after checks, and a reply note per state. The people checkout is at 71a80d50 (your report); if it must move for these states, say which commit and why before the load. Expected from `b22ff5e` at fork main `6ef8b7db2b` (recheck the counts at the checkout you use; West Virginia had a data commit `bd41897c8a` on 12-03): **Delaware 147 files, 4 places; West Virginia 424 files, 4 places**. **Stop and report** if `--safe` shows any other number than the files, any "went missing"/retirement line, or any other state in the output.

## NOT approved
Any scrape, collect or load of bills; any manifest change or switch-on of Delaware or West Virginia; any other state's people; the Delaware or West Virginia timing, LegBot, scorecards, polls or Voatz; any restart.

Tickets: OPEN-146 (plan), OPEN-1023 (DE), OPEN-990 (WV). Previous notes: `b22ff5e`, your reply `f336939`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
