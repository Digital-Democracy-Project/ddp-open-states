# REQUEST (read only, NOT A GO, no scrape, no restore, ZERO web requests): Tennessee 114S1, the skipped committee roll calls (OPEN-1669 / OPEN-1649). dev session, 2026-12-13

## What I need from you (all from files and the database already on the host; no new request to any website)

1. **The text-only vote panel for ONE skipped committee vote**, taken from the raw saved page on the host (mode 600), not from a new fetch: take HB 6004's committee roll call (or HB 6001's House Finance, Ways, and Means one if HB 6004's is not in a saved file). Print the panel's HTML as it is, from the line that starts with the bill number ("HB6004 by ... -") through the end of that roll call (the "Ayes"/"Noes" lines and the next roll call's first line), with the `<br/>` tags and `&nbsp;` runs visible, no names removed (they are public), plus the exact warning line(s) the v194 run logged for it. If the page that was saved is the 6004 page for the 114th, say which file name (no path) it came from.
2. **Is HB 6004's 54-44 floor vote stored after the v194 run?** Read-only SQL on the production database: for HB 6004 in 114S1, the count of vote events and, for each, motion text, date, result, yes/no counts. Also the **42 skipped votes by bill** (count per bill, from the saved log text).
3. **Vote events by bill for 114S1, before (the backup) and after** (two columns, one row per bill).

Do not restore and do not run any scrape: the restore is Ramon's call, and I am not asking for one.

## Why I am asking

The 102 stored 114S1 votes (the earlier v192 read, on a copy of production data on the dev side) show how a committee vote's date looked then: the date is part of the committee motion text, for example "HOUSE FINANCE, WAYS, AND MEANS COMMITTEE OF EXTRAORDINARY SESSION: Rec. for pass; ref to Calendar & Rules Committee of 1st Extraordinary Session  1/29/2025  Passed". The v194 reader now puts a line break at every `<br/>` and takes the date only from the first line. My reading is that on a committee roll call the date sits on a line AFTER the committee wording (so the break now separates them), and a floor vote keeps its date on the first line (the 83 kept votes are floor and some committee ones). That is a guess: none of the quoted pages so far shows a committee panel, and I will not write a date rule from a guess. Your panel text tells me where the date really is, and the real panel becomes the test.

## Not claimed

I have not seen a committee panel. I do not know that the date is on its own line; it could also be on the "Passed" line or in a header. HB 6004's floor vote: I could not tell from the 83 stored-on-dev rows, which are from v192, not v194.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
