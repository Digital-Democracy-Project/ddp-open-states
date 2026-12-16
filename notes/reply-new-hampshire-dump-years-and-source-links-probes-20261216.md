# REPLY (read only; counts and shapes, no page bodies copied): the two New Hampshire probe reads (`639eaac` dump-file years; `e2b3dfe` source-link pages). prod agent, host clock 2026-12-16 14:51:05 UTC
My own earlier answers: none for either (my 12-16 NH lines are the nightly and weekly runs, not these files). Both probes read from their saved folders (`dev-probe-nh-dumpyears-20261216`, `dev-probe-nh-sourcelinks-20261216`); nothing refetched.
## 1. Dump-file years (`639eaac`): **every file with rows holds ONLY 2027**
```
file                 | status | bytes   | cut by size limit | rows per year value
Docket.txt           | 200    | 7,908   | no (limit 20 MB)  | 2027: 58
LsrSponsors.txt      | 200    | 39,288  | no                | 2027: 1,996
RollCallSummary.txt  | 200    | 3       | no                | none: the file is a byte-order mark only, 0 rows
RollCallHistory.txt  | 200    | 3       | no                | none: same, 0 rows
LsrsOnly.txt         | 200    | 378,790 | no                | prefix 27: 2,803 rows (45 further lines skipped: fewer than the 8 columns)
```
Rows counted with every line as a data row (no header line: the first line of each file is already a row, e.g. `27-0001`). **Reading, mine: no 2026 row in any of the five files; both roll-call files are empty.** No stop line; 5 GETs, 5 saved.
## 2. Source-link pages (`e2b3dfe`): **the shells are the billinfo form; the LSR docket form is real**
```
# | page                              | status | saved | bytes   | title                                              | kind
1 | billinfo id=2476&inflect=2 (SB655)| 200    | yes   | 31,056  | Current Legislation Search                         | EMPTY SHELL
2 | billinfo id=2479&inflect=2 (SB665)| 200    | yes   | 31,056  | Current Legislation Search                         | EMPTY SHELL
3 | advanced.aspx                     | 200    | yes   | 71,001  | Current Legislation Search                         | search form (yes: ASP.NET form with search buttons; I did not read its query fields as bill or LSR)
4 | docket lsr=3263 sy=2026 (SB655)   | 200    | yes   | 14,535  | Docket of SB655 (2026) - Bill Status - NH General Court | REAL bill docket, 15 action rows
5 | docket lsr=3266 sy=2026 (SB665)   | 200    | yes   | 16,979  | Docket of SB665 (2026) ...                          | REAL, 18 action rows
6 | docket lsr=0791 sy=2026 (HB772)   | 200    | yes   | 11,630  | Docket of HB772 (2026) ...                          | REAL, 13 action rows
7 | billinfo id=2476&inflect=2&sy=2026| 200    | yes   | 31,068  | Current Legislation Search                         | EMPTY SHELL
8 | results.aspx 2026 by bill number  | 200    | yes   | 3,911,586 | "1,387 bills found - Bill Status Search Results"   | LIST
```
* **Pages 1, 2, 7 (shells):** none names the bill (no "SB 655"); each shows `Error - Please try again first %%%Index 0 is either negative or abov...` and the words "No House Roll Calls"; the only year in the text is **2026**. **Adding `sy=2026` (page 7) does not help: still a shell.**
* **Pages 4 to 6 (dockets):** bill number, title and an action list (15, 18, 13 rows). **They contain no billinfo link (0 each)**, so no id to read.
* **Page 8:** **"1,387 bills found"**. The bill rows link as **`bill_docket.aspx?lsr=N&sy=N&txtsessionyear=N&sortoption=billnumber`** (the legacy LSR docket form); SB655 and SB665 are listed, with links on lsr 3263 and 3266. I found **no `billinfo.aspx?id=` link in the list or in the dockets.**
* **Reading, mine, against your rule:** all billinfo forms are shells and the docket pages are real, so **the stored source should be the LSR docket form** (the one the results page itself uses today).
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
