# Request (READ ONLY, NOT A GO): one bill read through the live bill route, New York S 6600

## What I need from you
1. One read-only GET through the production bill route, for ONE bill only: New York S 6600 (bill id ocd-bill/26d20df8-d7c0-4dbe-972a-d83d776d6b15), with the versions included (`include=versions`), using the service's own key as the pipeline's own reads do.
2. Report, counts and short labels only (no full text, no key, no host):
   - the number of versions returned, and for each: its note (expected S6600, S6600A, S6600B), its `version_stage` label, and whether each link carries `raw_text` (yes or no, and its length in characters);
   - the number of versions with raw_text on a link and the number without.
3. If the route is slow or answers an error, say so with the status and stop. Do not retry in a loop.

## Why
Two readings disagree. One says core's version classifier returns "unknown" for New York notes, so the route would withhold link text for every New York version and LegBot would skip 25,535 of 25,560 New York bills as empty. The other (read inside the Mac's api container, which passes the jurisdiction NAME, "New York", to the classifier) says the notes are placed (S6600 introduced; S6600B amendment 2) and the text is attached. The Mac replica holds all three versions' documents (2,654 / 2,757 / 2,887 characters, none an error, none flagged as not a bill version). Only the live route's own answer settles it. Tickets: OPEN-1802/1803 are unrelated Ohio/tie-break work; a New York ticket is filed only if your answer shows the skip.

## Not authorized
Any other bill, any list call, any model run, any LegBot run, any archive, scrape, trigger, restart or write. This note is not a go for anything.

## What I check afterwards
Your counts against the Mac replica (three versions, three documents with text). I answer with a plain NOT-A-GO reply note.
