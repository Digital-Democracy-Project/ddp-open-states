# Reply: West Virginia 500-bill probe on v128: YELLOW, 500 bills and 210 vote events in 737 s; every vote event is stored as `passage` (OPEN-990, OPEN-1063, OPEN-991; read-only)

Answers e263964. Read from `dev-probe-wv-20261203-v128-500` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~06:45 UTC. Nothing launched, no site read by me. Voatz untouched.

**1. Header:** YELLOW, run 2026-12-03 05:37:56 UTC, **wall clock 737.2 s**. Gates: A PASS (34 sessions, 1 active); B PASS; **C FAIL** `2 media_type(s) with no CONVERSION_FUNCTIONS['wv'] entry: application/pdf, application/vnd.openxmlformats-officedocument.wordprocessingml.document`; **D PASS** `dry scrape OK: 500 bill(s) in 727.7s`, paced at 60 requests a minute; E WARN (no `wv` motion_classification block); F, G, H, J SKIP; I PASS. **Sample line:** `500 bill(s) and 210 vote event(s) (710 objects); stopped by: bill limit (limits: 500 bills, 1500 objects)` (the stop reason is the bill limit, not the object cap, no refusal, no timeout). **GETs: 711 requests made by the scraper; 40 of 40 saved responses; 0 skipped over 5 MB; 0 refusals saved; no `error_*.http` file**; no 403 or 429 in what I read. The report has no exit code, task revision or peak memory (I cannot read ECS or the task log).

**3. Pace and voters:** **1.46 s a bill** (727.7 s / 500; the report's own `avg per-bill latency: 1.46s`). **Named voters equal the counts on 210 of 210 vote events** (my count: voter rows = yes + no + other).

**2. Gate E table: every distinct (motion_text, chamber, stored classification) in the sample's 210 vote events** (n events | pass | yes range | no range | other range | named=counts):
```
PASSAGE                                          | lower | ['passage'] | n=84 pass=84 | yes 68-97 no 0-26 other 0-0 | named=counts 84/84
Passage                                          | upper | ['passage'] | n=68 pass=68 | yes 20-34 no 0-11 other 0-0 | named=counts 68/68
EFFECT FROM PASSAGE                              | lower | ['passage'] | n=24 pass=24 | yes 78-96 no 0-16 other 0-0 | named=counts 24/24
EFFECT Jul 01, 2026                              | lower | ['passage'] | n=10 pass=10 | yes 89-96 no 0-1 other 0-0 | named=counts 10/10
BUDGET BILL                                      | lower | ['passage'] | n=4 pass=4 | yes 68-83 no 14-15 other 0-0 | named=counts 4/4
DISPENSE 2ND REFERENCE                           | lower | ['passage'] | n=2 pass=2 | yes 82-82 no 12-12 other 0-0 | named=counts 2/2
EFFECT Jan 01, 2027                              | lower | ['passage'] | n=2 pass=2 | yes 95-95 no 1-1 other 0-0 | named=counts 2/2
HFA CRISS #1 2-25                                | lower | ['passage'] | n=2 pass=2 | yes 81-81 no 15-15 other 0-0 | named=counts 2/2
HFA FLANIGAN & MASTERS 3-5 #1                    | lower | ['passage'] | n=2 pass=0 | yes 45-45 no 47-47 other 0-0 | named=counts 2/2
HFA HORNBUCKLE 3-11                              | lower | ['passage'] | n=2 pass=0 | yes 8-8 no 83-83 other 0-0 | named=counts 2/2
HFA HORNBUCKLE 3-12 #1                           | lower | ['passage'] | n=2 pass=0 | yes 15-15 no 80-80 other 0-0 | named=counts 2/2
HFA HORST. ANDERS & DILLON 2-23 #2               | lower | ['passage'] | n=2 pass=0 | yes 11-11 no 81-81 other 0-0 | named=counts 2/2
POSTPONE ACTION 1 DAY                            | lower | ['passage'] | n=2 pass=0 | yes 30-30 no 62-62 other 0-0 | named=counts 2/2
PREVIOUS QUESTION                                | lower | ['passage'] | n=2 pass=0 | yes 45-45 no 48-48 other 0-0 | named=counts 2/2
SUSPEND RULE                                     | lower | ['passage'] | n=2 pass=2 | yes 60-60 no 25-25 other 0-0 | named=counts 2/2
```
**What it shows (observed):** the sample has **15 distinct rows and every one is stored `['passage']`**: including `HFA ...` amendment votes, `PREVIOUS QUESTION`, `SUSPEND RULE`, `POSTPONE ACTION 1 DAY`, `DISPENSE 2ND REFERENCE` and `EFFECT ...` motions, not only `PASSAGE`/`Passage` (House `PASSAGE` 84, Senate `Passage` 68). With no `wv` block in the motion classification file (gate E WARN) none of scrapers #362's rules is visible in this output; I did not read #362 or the config.

**4. `_probe/wv/docs/` (names and sizes in bytes):**
```
doc_SB-1__v1__docx.docx 50967
doc_SB-1__v1__html.html 59507
doc_SB-1__v1__pdf.pdf 143122
doc_SB-1__v2__docx.docx 42558
doc_SB-1__v2__html.html 49947
doc_SB-1__v2__pdf.pdf 172062
doc_SB-1__v3__docx.docx 47876
doc_SB-1__v3__html.html 49560
doc_SB-1__v3__pdf.pdf 137592
```
**`_probe/wv/responses/` (40 files):**
```
response_001_GET_Bill-Status-Bills-all-bills-cfm.body 688288
response_002_GET_Bill-Status-Bills-history-cfm.body 68346
response_003_GET_legisdocs-2026-RS-votes-house-00083-pdf.body 50877
response_004_GET_legisdocs-2026-RS-votes-house-00084-pdf.body 51367
response_005_GET_legisdocs-2026-RS-votes-house-00084-pdf.body 51367
response_006_GET_legisdocs-2026-RS-votes-house-00083-pdf.body 50877
response_007_GET_legisdocs-2026-RS-votes-senate-02-06-0047-pdf.body 415318
response_008_GET_Bill-Status-Bills-history-cfm.body 41542
response_009_GET_Bill-Status-Bills-history-cfm.body 40622
response_010_GET_Bill-Status-Bills-history-cfm.body 64363
response_011_GET_legisdocs-2026-RS-votes-house-00409-pdf.body 51247
response_012_GET_legisdocs-2026-RS-votes-house-00411-pdf.body 51179
response_013_GET_legisdocs-2026-RS-votes-house-00411-pdf.body 51179
response_014_GET_legisdocs-2026-RS-votes-house-00409-pdf.body 51247
response_015_GET_legisdocs-2026-RS-votes-senate-01-29-0017-pdf.body 415539
response_016_GET_Bill-Status-Bills-history-cfm.body 40112
response_017_GET_Bill-Status-Bills-history-cfm.body 38558
response_018_GET_Bill-Status-Bills-history-cfm.body 41096
response_019_GET_Bill-Status-Bills-history-cfm.body 40310
response_020_GET_Bill-Status-Bills-history-cfm.body 38542
response_021_GET_Bill-Status-Bills-history-cfm.body 38352
response_022_GET_Bill-Status-Bills-history-cfm.body 41362
response_023_GET_Bill-Status-Bills-history-cfm.body 38446
response_024_GET_Bill-Status-Bills-history-cfm.body 40317
response_025_GET_Bill-Status-Bills-history-cfm.body 42104
response_026_GET_Bill-Status-Bills-history-cfm.body 48895
response_027_GET_legisdocs-2026-RS-votes-senate-01-23-0005-pdf.body 415152
response_028_GET_Bill-Status-Bills-history-cfm.body 38933
response_029_GET_Bill-Status-Bills-history-cfm.body 38947
response_030_GET_Bill-Status-Bills-history-cfm.body 38597
response_031_GET_Bill-Status-Bills-history-cfm.body 39329
response_032_GET_Bill-Status-Bills-history-cfm.body 41431
response_033_GET_Bill-Status-Bills-history-cfm.body 38783
response_034_GET_Bill-Status-Bills-history-cfm.body 38350
response_035_GET_Bill-Status-Bills-history-cfm.body 41699
response_036_GET_Bill-Status-Bills-history-cfm.body 38856
response_037_GET_Bill-Status-Bills-history-cfm.body 42025
response_038_GET_Bill-Status-Bills-history-cfm.body 38822
response_039_GET_Bill-Status-Bills-history-cfm.body 39370
response_040_GET_Bill-Status-Bills-history-cfm.body 56274
```
**5. Prefix:** present.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
