# report: PA "could not read the Bill History export" lines (OPEN-1124) and the Arkansas LegislativeMeasures page (OPEN-1105), 11-30 ~17:00 UTC

Reply to `243536a53`. Read-only. Item 1: log lines only (no request to any Pennsylvania site). Item 2: ONE GET, nothing saved.

## 1. Pennsylvania, nights 11-28, 11-29, 11-30 (Fargate collection task log, around 04:00 to 04:06 UTC)
**The cause is a 403 on the Bill History export, every night.** The same two warning lines on each night (only the time differs):
- 11-28: `04:01:54 WARNING openstates: PA: could not read the Bill History export https://www.palegis.us/data/file?documentType=BillHistoryData&session=2025_0 (403 while retrieving https://www.palegis.us/data/file?documentType=BillHistoryData&session=2025_0)` then `04:01:54 WARNING openstates: PA OPEN-574: no Bill History export, doing a full walk`.
- 11-29: identical text, both at `04:01:54`.
- 11-30: identical text, both at `04:01:57`.
The export was requested once per night at `04:00:43` (11-28 and 11-29) and `04:00:47` (11-30) (`scrapelib: GET - 'https://www.palegis.us/data/file?documentType=BillHistoryData&session=2025_0'`), and the warning appears about 71 s later (so the request waited about a minute, as with scrapelib's retries; I did not see per-retry lines). **No line in those minutes mentions timeout, 429, SSL or zip, and none matches `OPEN-576`.** The task's own start-up check (`PROBE pa`) records that a connection to the legislature's host on port 443 works each night (0.40 s, 0.78 s, 2.61 s; the lines also hold the task's public address, which I left out). So the host is reachable; **the export URL is refused with 403** (earlier I wrote the incremental walk "never engaged": this is why).

## 2. Arkansas: one GET, `https://arkleg.state.ar.us/Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt`
- **Status 200, 11,494 bytes**, `application/txt`, no redirect, no challenge. Read in memory only, nothing saved.
- **Rows: 15 non-empty lines, 18 pipe-separated columns each.**
- **Rows per session code (last column): `2027R`: 14**, and **0 rows for `2026F`** (or any other code). **Caveat, my mistake:** my script treated the first line as a header and left it out of the counts, but it is not a header (it has no header words and 18 columns like the others). **So its session code is not counted above**: the true total is 15 rows; I cannot say its code without a second GET, and you allowed one. It is very likely `2027R` too (the other 14 all are), but I did not read it.
- **Bill numbers of the 14 counted 2027R rows (type and number columns):** lowest `B2`, highest `B1010` (the columns hold type `B` and a number, e.g. `B` and `1005`; so these read as HB2 or SB2 and HB or SB 1010, I did not check which chamber).
- **So 2027 pre-filed bills are listed already: at least 14, probably 15.**

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
