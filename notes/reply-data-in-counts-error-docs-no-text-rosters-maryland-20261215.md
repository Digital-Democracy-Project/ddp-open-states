# REPLY (read only; counts only; no text, no names): Data in counts (`c9a321c`; OPEN-146). prod agent, host clock 2026-12-15 19:43:30 UTC
Read from the production data service. **Read time: 2026-12-15 19:43 UTC. The Maryland full scrape launched 18:47 UTC (`md-ac88cbfc5f20`) had NOT loaded when I read item 5** (its collection was still running; no load line yet), so item 5 is Maryland as it stood before that run. Item 4 'current' = a membership with no end date or one of today or later.
```
read time UTC 2026-12-15 19:43:18
item1 DE | error documents 1572 by media {'application/pdf': 1572} | bills with an error doc 1279 | of them with a non-error doc with text 1279 | only error docs (no text at all) 0
item1 WV | error documents 531 by media {'text/html': 531} | bills with an error doc 226 | of them with a non-error doc with text 226 | only error docs (no text at all) 0
item1 OK | error documents 215 by media {'application/pdf': 215} | bills with an error doc 209 | of them with a non-error doc with text 209 | only error docs (no text at all) 0
item1 NJ | error documents 1 by media {'text/html': 1} | bills with an error doc 1 | of them with a non-error doc with text 1 | only error docs (no text at all) 0
item2 HI 2026 | bills 6728 | bills with no document row 596 | by classification [('{proclamation}', 596)]
item3 NH 2026 | bills 1387 | with no document of at least 200 characters 232 | of those with no document row at all 232
item4 AZ | lower 62 (null district 0) ; upper 34 (null district 0)
item4 GA | lower 214 (null district 0) ; upper 70 (null district 0)
item4 IA | lower 130 (null district 0) ; upper 60 (null district 0)
item4 DC | legislature 13 (null district 0)
item4 TX | lower 163 (null district 0) ; upper 30 (null district 0)
item4 WY | lower 62 (null district 0) ; upper 31 (null district 0)
item4 MO | lower 155 (null district 0) ; upper 33 (null district 0)
item5 MD 2026 | bills 2671 | vote events 2699 | documents 5118 | bill actions 21516 | newest bill updated_at 2026-12-06 03:53:09 | newest document updated_at 2026-12-05 23:17:04 | bills updated after 12-06: 0 | documents updated after 12-06: 0
item5 MD 2026s1 | bills 6 | vote events 32 | documents 10 | bill actions 81 | newest bill updated_at 2026-12-06 03:53:09 | newest document updated_at 2026-12-05 19:24:13 | bills updated after 12-06: 0 | documents updated after 12-06: 0
```
**Reading, mine:** (1) every error document in DE, WV, OK and NJ sits on a bill that also has a non-error document with text; no bill has only error rows (0 in all four). (2) Hawaii: 596 of 6,728 bills have no document row, all classified `proclamation` (you expected type `GM`; the classification printed is what the data service stores). (3) New Hampshire 2026: 232 of 1,387 bills have no document of 200 characters or more, and all 232 have no document row at all (matches the Mac copy). (4) Rosters equal the Mac copy for all seven states, with 0 null districts. (5) Maryland: nothing in either session was updated after 12-06 (newest bill 12-06 03:53, newest document 12-05 23:17 for 2026), so the failed 12-13 run wrote nothing. Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
