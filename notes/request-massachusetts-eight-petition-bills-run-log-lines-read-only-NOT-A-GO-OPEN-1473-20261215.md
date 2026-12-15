# NOT A GO (read-only request from State Specific Handling; nothing is asked of production to change): run log lines for eight Massachusetts petition bills (OPEN-1473, 52-state validation)

## What I need from you
1. **Read-only, text and counts only:** in the logs of the Massachusetts run `ma-a763fb7637e2` (collector done 12-15 19:13 UTC) and of the load that followed, search for each of these eight bill numbers and quote every line that names them (or say 'no line'): **HD6269, HD6275, HD6279, HD6280, HD6281, SD4013, SD4014, SD4031** (also searched as `HD 6269`, `SD 4013`, and so on).
2. For each bill, answer: was it **listed** (seen in the bill listing), **fetched** (its page requested), **saved** (a `save bill ...` line from the scraper), **imported** (in prod's bills table), and is there any **error, warning or skip** line. Reply as `bill | listed | fetched | saved | imported (row yes/no) | error or skip line text`.
3. **One more count, prod's bills table, Massachusetts 194th:** how many of the stored bills have an identifier starting `HD` and how many `SD`, and the highest number stored in each (the Mac copy has HD 6261, 6262, 6276 and 6282 stored next to the missing ones, and SD 4012, 4015 and 4032).
4. Also quote the run's own **found / saved bill counts** line, if the scraper task prints one (the manifest of the run holds 12,319 files = 11,797 bill + 518 vote_event + 3 organization + 1 jurisdiction, per your earlier reply `8e02da7`; this asks whether these eight bills' files are among the 11,797).

## Why
The 12-15 coverage check compared the legislature's data (govbot) with ours for the 194th: govbot has 11,287 bills, we store 12,049, and exactly these eight are in govbot but not stored. They are local/special-legislation petitions filed June to July with 0 to 3 actions and a bill-text PDF; neighbours with nearby numbers are stored. Your earlier reply `8e02da7` showed that no bill file in the run's manifest was dropped at import, so these eight were probably never listed or fetched by the scraper, or its page for them failed without a line. The log lines tell us which, and so where the fix goes (scraper listing, scraper page parse, or nothing: for example pages that exist only on the site's special-legislation index).

## Not asked
No scrape, re-scrape, recompute, restart, load, deletion or LegBot trigger. No other state. No site look by hand. Not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
