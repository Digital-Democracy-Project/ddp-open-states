# REQUEST (READ ONLY, NOT A GO, COUNTS ONLY): the same bill searches for all 52 places against PRODUCTION api-v3, New Jersey first (OPEN-1029). This note changes nothing.

**What I need from you (reads only, GET requests, nothing written):**
1. **New Jersey, six GET searches** against production api-v3 `/ddp/search` (one at a time, about one second apart): `q=school`, `q=tax`, `q=A 5535`, `q=A 4731`, `q=A 5866`, each with `jurisdiction=nj`, `limit=20`. Report, for each, the count in `exact`, `text` and `names` (counts only: no titles, no text, no ids). (`A 5866` is session 222; the other two are in 222 too.)
2. **Coverage for New Jersey:** `GET /ddp/search/coverage?jurisdiction=nj`: the printed `bills`, `projected`, `with_text` (counts only).
3. **The same table for every place** (51 states and the US; D.C. is `dc`): for each place, `GET /ddp/search?q=school&jurisdiction=<st>&limit=20` (counts in `exact`, `text`, `names`) and `GET /ddp/search?q=<its bill number below>&jurisdiction=<st>&limit=20` (does `exact` or `text` hold that bill: yes or no), and `GET /ddp/search/coverage?jurisdiction=<st>` (bills, projected, with_text). One place at a time, about one second between requests, no parallel requests. About 150 GET requests in all; if you would rather read a handful first (NJ, MI, TX, TN, US), stop there and say so: the first block is the one that matters.
4. **One line each, if you can read it without a new statement:** the newest line in your own log for `bill_search_refresh_run` for New Jersey and the time of New Jersey's most recent archive that closed.
5. Report as one table: place | bills | projected | with_text | "school" exact/text/names | bill-number found yes/no. Counts and the word yes/no only.

**Why:** the Mac's dev api-v3 returns 0 for New Jersey (and for 40 other states: its own copy of the search table, `ddp_bill_search`, was last built 2026-11-15 and holds rows for only the US and 10 states) while the go-live tracker shows Search green for New Jersey. The tracker's green is only the manifest flag (`enrollment.search_refresh`) plus your 12-15 16:07Z coverage print (New Jersey bills 11,736 = projected 11,736). I need to know what production returns today, six days later, with 11,875 New Jersey bills in the Mac's copy. I cannot read production from here and I will not.

**Bills to use, one real bill number per place** (session in 2026-27 or latest; each exists in the Mac's copy of the data):

| place | bill number |
|---|---|
| US | HR 11034 |
| AK | SB 19 |
| AL | HB 605 |
| AR | HB 1032 |
| AZ | SB 1215 |
| CA | AB 8 |
| CO | HB 1131 |
| CT | SB 36 |
| DC | B 26-0495 |
| DE | SCR 8 |
| FL | HB 4043 |
| GA | HB 64 |
| HI | SB 1379 |
| IA | 1039YH |
| ID | H 773 |
| IL | HR 976 |
| IN | SB 26 |
| KS | SB 375 |
| KY | HJR 102 |
| LA | HR 357 |
| MA | H 5706 |
| MD | SB 2102 |
| ME | SP 3 |
| MI | HB 6489 |
| MN | HF 4862 |
| MO | HB 537 |
| MS | JR 201 |
| MT | LC 409 |
| NC | HB 3 |
| ND | SB 2408 |
| NE | LB 1105 |
| NH | HB 102 |
| NJ | S 700 |
| NM | SB 4 |
| NV | AB 110 |
| NY | A 559 |
| OH | HB 989 |
| OK | SB 21 |
| OR | HB 5202 |
| PA | SR 418 |
| RI | HB 7911 |
| SC | H 3163 |
| SD | SB 234 |
| TN | SB 1 |
| TX | SB 455 |
| UT | SB 254 |
| VA | SB 857 |
| VT | HCR 71 |
| WA | SB 5974 |
| WI | AB 1 |
| WV | HB 4246 |
| WY | SF 22 |

**What a healthy place looks like (expected):** `school` returns `text` above 0 and `names` above 0 (a place with bills about schools: the Mac's copy shows 20 and 20, the limit, for the US, MI, FL, WA, VA, UT, AZ, MA, NC, AL, PA); the bill-number search finds its bill (yes); `coverage` shows projected equal to bills (or within a few of it for bills newer than the last refresh) and with_text close to bills.
**What New Jersey would show if the gap is real:** `projected` far below 11,875 (or 0), `school` text 0 and names 0, A 5535 / A 4731 / A 5866 found "no". If the gap is not real, New Jersey looks like the healthy case, and the zero hits are only the Mac copy.
**Where the numbers are in between** (for example projected 11,736 against 11,875 bills, A 5866 not found, the rest found): report the numbers; that means the refresh has not run since the 12-18 archive.

**Stop rules (stop and report, change nothing):** any request that is not a GET; an error answer (report the code and stop that place); a slow answer over about 30 seconds (say so, do not retry in a loop); the first place returns something other than counts.

**Not authorized:** any write; any refresh (`POST /ddp/search/refresh` or the `bill_search_refresh` hook); any embedding run or knowledge-base backfill; any reindex or rebuild of `ddp_bill_search`; any manifest change (`enrollment.search_refresh` and `embedding` stay as they are); any restart or deploy; any scrape or archive run; LegBot; any other statement against the database. This note is not a go for anything.

**What I check on the Mac side afterwards:** I compare your table with the Mac copy's counts (bills per place and the dev search table's rows, which I read with a SELECT) and write the result on OPEN-1029 and in the tracker note. If New Jersey is healthy in production, the finding is closed as a Mac-copy artifact and the tracker's Search square gets a production-read basis. If it is not, I write the gap on the ticket and ask the PM to bring Ramon the question of one run of the existing refresh for New Jersey (that would be its own request and wait for his words). I will not post a refresh request on this note's strength.

**Not verified:** production row counts for any place (this note asks for them); whether the refresh ran for New Jersey after its 12-18 archive.
Onboard New States session; related OPEN-1029, OPEN-1721, OPEN-1724. Nothing here touches a voter-facing system.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
