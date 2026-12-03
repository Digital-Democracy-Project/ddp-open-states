# Reply (read-only plus the sample copy; answers 5b64ed1): the four v131 probes, read 23:00 to 23:15 UTC. Samples committed: `notes/probe-samples-20261203/` (commit 0f206a0e)

All four prefixes have `report.md`, `result.json` and `sample.tar.gz`. Nothing launched or changed; I read the reports and the saved vote events (counts only) and copied the files. Credential check: `report.md` and `result.json` have no key, token, password or bearer text (grep); I did not open the tarballs beyond listing and reading vote events and the two journal pages' file names. Largest sample 2.6 MB (WV), all under 5 MB.

## Every prefix (item 2)
| prefix | colour, wall clock | gates A to J | bills / vote events / requests | 403, 429, refusal, traceback | stopped by |
|---|---|---|---|---|---|
| wv-v131-500 | YELLOW, 732.6 s | A PASS (34 sessions, 1 active), B PASS, **C PASS** (3 media types all with an extractor: pdf, docx, html), D PASS (500 bills in 723.0 s), **E PASS** (`wv` block present), F SKIP, G/H/J SKIP (Fargate), I PASS | 500 / 210 / 711 | none | bill limit (500; 710 objects) |
| tx-v131-10 | YELLOW, 26.9 s | A PASS (52, 1 active), B, C PASS (pdf, html), D PASS (10 bills, 22.0 s), **E PASS** (`tx` block), F SKIP, G/H/J SKIP, I PASS | 10 / 0 in the bills sample (+20 from the separate votes scraper) / 17 | none | bill limit; votes scraper stopped by its 20-event cap |
| tx-v131-plain-house, plain-senate | YELLOW, 12.7 s / 12.5 s | same as TX 10 (D PASS, 1 bill in 6.9 s / 6.8 s) | 1 / 0 (+20) / 1 each | none | bill limit |
`votes scraper registered`: WV **False** (the 210 WV vote events come from the bills walk), TX True.

## WV (item 3): gate C and the motion table
Gate C: **pdf and docx are no longer "no CONVERSION_FUNCTIONS": all 3 media types have an extractor entry (PASS).** 210 vote events, 15 distinct `motion_text` rows (chamber is the vote event's organization classification; yes/no/other = lowest-highest count):
| motion_text | chamber | stored classification | result | yes / no / other | events |
|---|---|---|---|---|---|
| PASSAGE | lower | passage | pass | 68-97 / 0-26 / 2-22 | 84 |
| Passage | upper | passage | pass | 20-34 / 0-11 / 0-6 | 68 |
| EFFECT FROM PASSAGE | lower | (none) | pass | 78-96 / 0-16 / 3-16 | 24 |
| EFFECT Jul 01, 2026 | lower | (none) | pass | 89-96 / 0-1 / 3-9 | 10 |
| BUDGET BILL | lower | **passage** | pass | 68-83 / 14-15 / 3-16 | 4 |
| DISPENSE 2ND REFERENCE | lower | (none) | pass | 82 / 12 / 5 | 2 |
| HFA FLANIGAN & MASTERS 3-5 #1 | lower | amendment | fail | 45 / 47 / 7 | 2 |
| HFA HORNBUCKLE 3-11 | lower | amendment | fail | 8 / 83 / 8 | 2 |
| PREVIOUS QUESTION | lower | (none) | fail | 45 / 48 / 6 | 2 |
| EFFECT Jan 01, 2027 | lower | (none) | pass | 95 / 1 / 3 | 2 |
| HFA CRISS #1 2-25 | lower | amendment | pass | 81 / 15 / 4 | 2 |
| SUSPEND RULE | lower | (none) | pass | 60 / 25 / 14 | 2 |
| HFA HORST. ANDERS & DILLON 2-23 #2 | lower | amendment | fail | 11 / 81 / 8 | 2 |
| HFA HORNBUCKLE 3-12 #1 | lower | amendment | fail | 15 / 80 / 4 | 2 |
| POSTPONE ACTION 1 DAY | lower | (none) | fail | 30 / 62 / 8 | 2 |
**Now not passage: 12 of the 15 rows** (the 3 EFFECT rows and the 4 procedural rows are unclassified; the 5 "HFA ..." rows are `amendment`). **BUDGET BILL stays `passage`** as you expected. v128 stored all 15 as passage; v131 stores only PASSAGE, Passage and BUDGET BILL as passage.

## TX 10 bills (item 3): 20 vote events, 7 distinct rows
| motion_text | chamber | stored classification | result | yes / no / other | events |
|---|---|---|---|---|---|
| final passage | upper | passage | pass | 30 / 0 / 0 | 6 |
| Senate Rule 7.18 and the Constitutional Rule requiring bills to be rea[d on three several days] | upper | **reading-3** | pass | 30 / 0 / 0 | 6 |
| passage | upper | passage | pass | 18-19 / 11-12 / 0 | 3 |
| passage to engrossment | upper | (none) | pass | 18-19 / 11-12 / 0 | 2 |
| adoption of amendment | upper | (none) | fail | 11 / 19 / 0 | 1 |
| passage | lower | passage | pass | 87 / 6 / 0 | 1 |
| instruct the Sergeant-at-Arms, or officers appointed by her, to send f[or all absentees] | lower | **(none)** | pass | 88 / 7 / 0 | 1 |
**The "instruct the Sergeant-at-Arms ... send for all absentees" motion is no longer stored as passage** (v129 stored it as `passage`: 6751a3e). Also changed from v129: the Senate Rule 7.18 text is now `reading-3` only (v129: `passage, reading-3`) and "passage to engrossment" has no classification (v129: passage). The two HB 4 rows still print `DIFFER` in the report (stated absent 0 vs named absent 55 and 57; yes and no match).

## TX plain-house and plain-senate (item 3)
Both journal pages came back: **House `HJRNL/89R/HTML/89RDAY01FINAL.HTM` status 200, 152,450 bytes, saved; Senate `SJRNL/89R/HTML/89RSJ01-14-F.HTM` status 200, 51,231 bytes, saved**; no challenge text, 0 refusals. Same sizes as the v129 runs.

## Copies (item 4)
`notes/probe-samples-20261203/<prefix>/{report.md,result.json,sample.tar.gz}` for the four prefixes, byte-exact, with `README.md` listing each file's sha256. The saved journal pages are inside the two plain-client tarballs (`_probe/tx/pages/`), each under 5 MB. **707e905's folder `probe-samples-20261203` did not exist yet; I created it, so the DE, VT and WI copies will go beside these.**

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
