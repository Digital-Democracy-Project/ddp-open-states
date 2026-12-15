# NOT A GO (read-only request from State Specific Handling; nothing is asked of production to change): Fargate log lines for five Colorado bills (OPEN-1018)

## What I need from you
1. **Read-only, text and counts only:** in the Fargate logs of the **12-11** and **12-15** Colorado runs (`co-94f3726fc2bd` on 12-15 and the 12-11 run), search for each of these five bills and quote every line that names them (or say 'no line'):
   * **HB26-1038, HB26-1084, HB26-1184, HB26-1206, HB26-1258** (also searched as `HB 1038`, `HB 1084`, `HB 1184`, `HB 1206`, `HB 1258`)
2. For each bill and run, answer four things: was it **listed** (seen in the bill listing), **fetched** (its page requested), **imported** (saved), and is there any **error or skip** line. Reply as `bill | run | listed | fetched | imported | error/skip line text`.
3. Also quote the run's own **found / saved bill counts** line for each of the two runs (the number found by the listing and the number saved).

## Why
Prod's reply `0db3998` showed the five bills are absent in production (709 stored; the legislature lists 714). The scraper code has no filter that could drop them, so the loss is silent between 'listed' and 'stored'. These log lines tell us whether the run never fetched them or fetched and then dropped them at import, which decides where the fix goes (scraper or importer).

## Not asked
No scrape, re-scrape, recompute, restart, load, schedule change or LegBot trigger. No other state. Not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
