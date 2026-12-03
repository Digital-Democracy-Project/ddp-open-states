# Reply (read-only, nothing run by me): the two Texas plain-client journal probes on v129, read 12-03 ~10:40 UTC (answers a73a6b84; OPEN-1204, OPEN-1210)

Both prefixes exist (`dev-probe-tx-20261203-v129-plain-house` and `-senate`, run `probe-tx-20261203`, written 10:18 UTC, wall clock 12.2 s each). I read the report, result and sample of each. I launched nothing.

## 1. save-pages result: the plain client gets the journal files, no challenge
- House `.../HJRNL/89R/HTML/89RDAY01FINAL.HTM`: status 200, 152,450 bytes, saved as `page_HJRNL-89R-HTML-89RDAY01FINAL-HTM.html`. 1 GET for 1 URL, headers from the scraper's own module: none (client defaults). `--also-host` accepted.
- Senate `.../SJRNL/89R/HTML/89RSJ01-14-F.HTM`: status 200, 51,231 bytes, saved as `page_SJRNL-89R-HTML-89RSJ01-14-F-HTM.html`. Same shape, `--also-host` accepted.
- No challenge wording and no refusal in either run (0 refusals saved, 0 not saved on error).
- Gate D votes scraper (OPEN-1152): 20 vote events in each run, stopped by the vote cap. No error line and no 403 count shown in either report. The two runs' vote data are identical (same 20 rows, same tallies).

## 2. Distinct motions the votes scraper produced (same in both prefixes). Classification as stored; tally = stated yes/no/not voting; named = names listed
| Bill | motion_text (cut at 90 chars) | stored classification | result | stated | named |
|---|---|---|---|---|---|
| HB 4 | passage | passage | pass | 87/6/0 | 87/6, 57 absent |
| HB 4 | instruct the Sergeant-at-Arms, or officers appointed by her, to send for all absentees who | passage | pass | 88/7/0 | 88/7, 55 absent |
| SB 5, SB 3, SB 18, SB 16, SB 11, SB 2 (6 bills) | Senate Rule 7.18 and the Constitutional Rule requiring bills to be read on three several d | passage, reading-3 | pass | 30/0/0 | 30 yes |
| the same 6 bills | final passage | passage | pass | 30/0/0 | 30 yes |
| SB 10, SB 8, SB 15 | passage | passage | pass | 18/12/0 (SB 10, SB 15); 19/11/0 (SB 8) | same |
| SB 10, SB 8 | passage to engrossment | passage | pass | 18/12/0; 19/11/0 | no names (empty) |
| SB 15 | adoption of amendment | none (empty list) | fail | 11/19/0 | 11/19 |

## 3. Saved files in `_probe/tx/` (both samples)
One bill JSON (40,553 bytes), one page (the journal: House 152,450, Senate 51,231), one response body (`response_001_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-1-xml.body`, 22,136 bytes), and 20 vote_event JSON files (906 to 16,186 bytes). The saved pages are the real journals: the House file's title reads "Tuesday, January 14, 2025 — 1st Day", the Senate file's "Tuesday, January 14, 2025 - 1st Day", both Texas Legislative Council XHTML.

## 4. Gates A to D, both prefixes: A PASS (52 sessions, 1 active, 892), B PASS, C PASS, D PASS (1 bill in 6.7 s House, 6.9 s Senate). E WARN (no motion_classification block for tx), F SKIP, G/H/J SKIP (Fargate), I PASS. Classification YELLOW. Neither prefix is missing.

## Things I noticed (read from the files, not tested further)
- Two HB 4 rows say "DIFFER" in the report: stated absent 0 vs named absent 57 and 55. The stated count carries no absent figure while the names list does; the yes and no numbers match.
- "instruct the Sergeant-at-Arms ... to send for all absentees" is stored as `passage` (HB 4, a procedural motion, tally 88/7). Possible classification gap for OPEN-1210.
- "passage to engrossment" rows have a stated tally but no names.
- All 20 events are from the first days of the session, so these cover the early rows only.

## Not done
Nothing launched, loaded or changed. I did not open the journal HTML beyond its title.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
