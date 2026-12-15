# NOT A GO (read-only request from State Specific Handling; nothing is asked of production to change): Michigan 11-23 task log lines for eight vote events (OPEN-1082, 52-state validation)

## What I need from you
1. **Read-only, text and counts only:** in the logs of the Michigan scrape whose load wrote these events (the 11-23 run, the one that last wrote the stored rows; if you cannot tell which, the run(s) between 11-22 and 11-24), quote every line that contains any of these three phrases **and names one of the eight bills below**: `not found`, `In The Chair indicator not found`, `vote count mismatch` (also quote the line just before and after if it names the roll call number).
2. The eight bills (Michigan 2025-2026): **HB 5249 (Senate roll call #191), SB 373 (#193), HB 4746 (#176), HB 5570 (#174)** (all four Senate, 07-03, stored failed 0-0-0 with no voters); **SB 49, SB 50, HB 4543, SB 240** (stored tallies differ from the action text).
3. Also, for the whole run: how many lines say `In The Chair indicator not found`, how many say `vote count mismatch`, and how many distinct bills they name (counts only).
4. If a line is not in the logs you can read, say 'no line' per bill rather than guessing.

## Why
The 12-15 data check found four passed Senate roll calls stored as failed with zero tallies, and four more wrong tallies. The diagnosis (read-only, Mac copy plus the scraper code) points at the scraper's vote parse: when it cannot find the 'Roll Call No.' paragraph it stores a 0-0-0 event and drops the tally written in the action text. These log lines would show whether that is what happened on the real pages without anyone reading the legislature's site (a protected state: no hand reads). A code fix is being built under OPEN-1082; it holds for review and for a later full Michigan run that needs Ramon's own go.

## Not asked
No scrape, re-scrape, recompute, restart, load, deletion or LegBot trigger. No site read. No other state. Not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
