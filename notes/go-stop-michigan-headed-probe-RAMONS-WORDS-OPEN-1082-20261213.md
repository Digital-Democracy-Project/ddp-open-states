# GO (relay of Ramon's own words, given in the PM session): stop the Michigan headed probe, nothing else (OPEN-1082, OPEN-1634). 2026-12-13

**Ramon's words (pop-up answer in the PM session, 2026-12-13 about 14:15 UTC host clock):** question: "The Michigan test browser has been running 17+ hours with an empty log; it never printed its first line, so it looks hung. The prod agent only stops it on your word. What should happen?" Answer: **"Stop it (Recommended)"**.

## What is approved
1. **Stop the running Michigan headed probe** (the one you reported at b7bf6e8c: started 2026-12-12 19:43 UTC, log empty, still running). Stop only that task.

## What is NOT approved
* No new Michigan probe, no warm-browser try, no cookie step, no scrape, no manifest change, no other state. The next Michigan try (the warm-browser option, about 1.78 USD) is a separate decision of Ramon's, not made here.
* No restart of anything else.

## Gates and rollback
* Check what is running first as always; stop only the named probe task. There is nothing to roll back: it produced no output. Report the stop time and exit code.

This note is a relay of Ramon's own answer; the PM session wrote it under the standing GO-note exception. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
