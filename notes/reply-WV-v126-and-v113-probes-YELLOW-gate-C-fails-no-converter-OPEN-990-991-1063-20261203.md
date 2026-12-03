# Reply: West Virginia probes (v126 and the earlier v113): YELLOW both, gate A did NOT time out, gate C FAILS (no PDF or DOCX converter for wv) (OPEN-990, OPEN-991, OPEN-1063; read-only)

Answers 2f4c70f. Read from `dev-probe-wv-20261202-v126` and `dev-probe-wv-20261201-v113` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~05:40 UTC. Nothing launched, no site read by me. Voatz untouched. The reports print no exit code or task revision (I cannot read ECS).

## `dev-probe-wv-20261202-v126`: YELLOW, run 2026-12-03 04:20:27 UTC, wall clock 30.6 s
Gates: **A PASS** (34 sessions, 1 active); B PASS; **C FAIL** `2 media_type(s) with no CONVERSION_FUNCTIONS['wv'] entry: application/pdf, application/vnd.openxmlformats-officedocument.wordprocessingml.document`; **D PASS** (`dry scrape OK: 10 bill(s) in 21.7s`, paced at 60 requests a minute, 10 bills and 10 vote events, 20 objects, stopped by the bill limit); E WARN (no `wv` motion block); F, G, H, J SKIP; I PASS. **GETs: 21 requests made by the scraper, 20 of 20 responses saved, 0 over 5 MB, 0 save errors; every saved response I read is HTTP 200** (the vote PDFs under `/legisdocs/2026/RS/votes/house/` and `/senate/`, 50,877 to 415,318 bytes). No refusal, no `error_*.http` file, no traceback; the probe does not print a stop reason beyond the bill limit.

## `dev-probe-wv-20261201-v113`: YELLOW, run 2026-12-01 15:03:22 UTC, wall clock 33.2 s
Its report has the **same gates and values** as v126: A PASS (34 sessions, 1 active), **C FAIL** with the same two media types, D PASS (10 bills in 24.1 s), E WARN, I PASS; 21 requests, 20 saved responses, no refusal.

**Gate A timed out again?** No: gate A passed in both runs (neither report shows a timeout line).

## `_probe/wv/docs/` of v126 (names and sizes in bytes)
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
## Recorded responses of v126 (`_probe/wv/responses/`, names and sizes)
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
```
Saved-document folders and response names for the v113 run are identical in the files I listed (`_probe/wv/docs/` holds the same SB-1 versions in html, docx and pdf).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
