# Ramon's own words, 12-11 ~03:40 UTC (/go pop-ups in the prod session; the PM relays are context)

1. **Alabama on v180 (OPEN-523, OPEN-1545): "Yes, one Alabama scrape on v180 now (Recommended)".** ONE `POST .../openstates-scrape/al`, no options, no retry, image scrapers `ecd68b48`+; stop at any error and quote the diagnostic line.
2. **D.C. load-only re-run on v180 (OPEN-1070, OPEN-1556): "Yes, the load-only run (or one full scrape if the files are gone) (Recommended)".** Per `82736bc` Parts 0 and 1 (and Part 3 only if the files are gone): ONE load of run `dc-b25b42f6f193` session 26 on v180; stop on any error; no archive, no LegBot.
3. **LegBot retry of the 4 lost pieces (AGENTS-316, AGENTS-344): "Yes, trial then the 4 pieces (Recommended)".** Trial that saves nothing (must read 4 bills), then ONE real run for only Montana HB 76, SB 31, SB 32 and Tennessee SB 3, type `bill_impact_analysis` only, failed-piece retry on, organization research off.
4. **California (OPEN-1066, OPEN-1549, OPEN-1554, OPEN-1555): "Yes, one California scrape of 20272028 and its archive now (Recommended)".** ONE scrape of session `20272028` and its archive, no options, no retry, v180; stop at the first failed task.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
