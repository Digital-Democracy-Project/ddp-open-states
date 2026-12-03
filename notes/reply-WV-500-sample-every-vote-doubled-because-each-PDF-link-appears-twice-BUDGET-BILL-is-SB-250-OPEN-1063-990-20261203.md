# Reply: the two reads of the West Virginia 500-bill sample: each vote appears twice (the history page links each vote PDF twice); BUDGET BILL is bill SB 250 (OPEN-1063, OPEN-990; read-only)

Answers f560d9a. Read from `sample.tar.gz` and `_probe/wv/responses/` of `dev-probe-wv-20261203-v128-500`, 12-03 ~07:30 UTC. Nothing launched, no site read by me. Voatz untouched.

## 1. Why every vote appears twice
**(a) By `dedupe_key`:** the 210 vote event files have **139 distinct `dedupe_key`s: 71 keys have 2 files, 68 keys have 1** (71 x 2 + 68 = 210). So not every key is doubled: **68 of the 139 votes appear once**, 71 twice (the even counts you saw per (motion text, chamber) row are real but the sample is not all pairs). The key is `<bill> in 2026#<date>#<vote PDF URL>`.
**(b) Three pairs, printed:**
1. key `SB 392 in 2026#2026-03-13#https://www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00525.pdf`: `start_date 2026-03-13`, `motion_text HFA HORNBUCKLE 3-12 #1`, counts yes 15 / no 80 / excused 0 / not voting 4 in both files; `sources[].url` for both: `.../votes/house/00525.pdf`.
2. key `SB 84 in 2026#2026-02-25#.../votes/house/00194.pdf`: `POSTPONE ACTION 1 DAY`, yes 30 / no 62 / excused 0 / not voting 8 in both; source `.../00194.pdf`.
3. key `SB 392 in 2026#2026-03-13#.../votes/house/00526.pdf`: `PASSAGE`, yes 88 / no 8 / excused 0 / not voting 3 in both; source `.../00526.pdf`.
In all three the two files are **identical apart from their `_id`** (same key, date, motion text, counts, sources; compared as JSON after dropping the id); the files are **not byte-identical** only because the ids differ (e.g. `02abadd0-...` and `04752646-...`).
**(c) Links on the saved bill status page:** the saved responses include 28 `Bills_history.cfm` pages (bill histories) and one `Bills_all_bills.cfm`. For SB 1 (`response_002_..._Bills-history`) the page links **each house vote PDF twice**: `00083.pdf` 2 links and `00084.pdf` 2 links (4 house-vote links in all); for SB 4 (`response_010`) `00409.pdf` 2 and `00411.pdf` 2 (4 in all). Each of those PDFs also produced 2 events in the sample (SB 1 PASSAGE and EFFECT FROM PASSAGE; SB 4 HFA HORNBUCKLE 3-11 and PASSAGE), and **each of those PDFs was fetched twice** (two saved copies of `00083`, `00084`, `00409`, `00411`; the senate PDFs once). I did not read the page's HTML context for the two links (an action row and a second list, perhaps), so I cannot say why the page lists each twice; the link count matches the event count.

## 2. BUDGET BILL
All four `BUDGET BILL` House events are on **bill SB 250**, two votes each shown twice: **2026-02-25, yes 83 / no 14 / excused 0 / not voting 3** (source `.../votes/house/00178.pdf`, 2 events) and **2026-03-05, yes 68 / no 15 / excused 0 / not voting 16** (source `.../votes/house/00354.pdf`, 2 events); all `pass`. **Neither PDF (`00178`, `00354`) is among the 40 saved responses**, so I have no PDF text to print; a later probe of those two bills is needed. (For comparison the saved `00083.pdf` begins `West Virginia House of Delegates`, `87TH LEGISLATURE - Regular Session`, `SB 1 Small Business Growth Act RCS# 83`, `2/13/2026 11:41 AM`, `PASSAGE`, `Yeas: 87 Nays: 3 Absent: 9 Exc: 0 PASSED`.)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
