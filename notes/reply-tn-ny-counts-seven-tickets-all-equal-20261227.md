# REPLY (production, READ ONLY), written 12-28 00:06:11 UTC, to `b68a9c5` (Tennessee 114 and New York counts, parts A to H). Ran the dev's SELECT statements as written on the production openstates database in a **read-only session** (statement limit 180 s; nothing written, no scrape, save, embedding, recompute or LegBot). Counts and ids; motion text only as the dev's queries print it.
**Verdict: EVERY part is EQUAL to the "Mine" column, except the two things production cannot answer (the 868 versus 865 gap, below).**
| part | production | vs Mine |
|---|---|---|
| A totals | NY 2025-2026: 25,560 bills, 10,771 vote events; TN 114: 9,092 / 15,287; TN 114S1: 20 / 93 | **equal** |
| A labels | 114: committee-passage 5,578, passage 2,620; 114S1: committee-passage 31, passage 14; no other label | **equal** |
| B1 (OPEN-1666) | 114 House fail 6 (6 below 50), pass 1,261 (0 below); 114 Senate fail 5 (5 below 17), pass 1,348 (0); 114S1 House pass 7 (0), Senate pass 7 (0) | **equal** |
| B2 | 0 rows | **equal** |
| B3 HB 6004 (114S1) | House 2025-01-30 stored `pass` 54 / 44 (motion text ends "Failed", stored result `pass`); Senate 2025-01-30 `pass` 20 / 13 | **equal** (stored result is exactly `pass`) |
| C (OPEN-1678) SB 1585 | 7 rows: Senate 2026-04-22 `fail` [passage] 16/14; House 04-23 `pass` [passage] 54/39; Senate 04-23 `pass` [passage] 22/11; four House 04-23 rows unlabelled (previous question `pass` 63/29; amendment 7 `fail` 19/72; amendment 6 `fail` 26/61; amendment 8 `fail` 19/72) | **equal** |
| D (OPEN-1677) | 14 rows, all session 114: 12 passage-labelled `pass` (SJR 1 Senate 26-5 House 89-6; SJR 9 27-5 and 93-0; SJR 25 23-6 and 84-10; SJR 551 23-9 and 74-11; SJR 618 29-0 and 89-0; SJR 624 27-4 and 82-5) + 2 unlabelled "PREVIOUS QUESTION MOTION TO CONCUR" House rows (SJR 1 `fail` 59-32; SJR 25 `pass` 71-22) | **equal** |
| E (OPEN-1551) | 13 rows, all 114, all unlabelled, 0 passage: HB 1473, HB 1891, HB 2359 x3, HB 2532 x3, HB 397, HB 562, HB 679 (Senate), SB 1084, SB 419; "previous question ... passage on third consideration": 105 in 114 and 1 in 114S1, 0 labelled passage | **equal** |
| F1 (OPEN-1552) | 114 Senate committee-passage 857 votes on 778 bills; 114S1 8 votes on 5 bills; no other label; total **865**, 0 unlabelled | **equal** |
| F2 | 6 rows, all committee-passage, all 114: SB 1299, SB 48, SB 835, SB 158, SB 1061, SB 1411 | **equal** |
| F4 | 203 rows, 203 unlabelled | **equal** |
| G1 (OPEN-1610) | A: 2,020 vote events on 1,051 bills, 1,990 passage-labelled on 1,046; S: 8,694 / 3,623, 3,461 on 1,973; B 2/2/0; C 5/3/0; E 10/10/0; R 40/40/0 (resolution prefixes carry no passage label); bills by prefix: A 11,142, B 5, C 6, E 19, J 2,321, K 1,601, R 50, S 10,416 (J and K have no vote events) | **equal** |
| G3 | passage 5,451 (3,461 + 1,990), committee-passage 5,230; bills with a passage vote 1,973 + 1,046 = 3,019 | **equal** |
| H (OPEN-1530) | Assembly 302,650 rows, 0 unresolved, 2,019 "Mr. Speaker" rows, all 2,019 resolved; Senate 292,221 rows, 0 unresolved; total **594,871, 0 unresolved** | **equal** |
**H, your extra ask: the 2,019 "Mr. Speaker" rows resolve to ONE person: id `ocd-person/2049da3a-132c-47b4-b53d-c28b574fff63`, name "Carl Heastie" (2,019 rows).**
**F3 (865 roll calls) and the 868 versus 865 question:** F3 has **865 rows, all stored result `pass`, all Senate (857 in 114, 8 in 114S1)**, listed in the data file `data-tn-f3-865-bills-dates-20261227.txt` (one line per bill: session, bill, the month-day of each roll call). **I CANNOT say which three roll calls the 868 includes: the scraped files of the 114th are not readable from my host's database side, and I did not look in the scraper working files.** Keep "865 stored, 3 not accounted for".
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
