# Reply: Texas v111 probe FAILED on the narrowed port rule (data port 28562 is outside 29000-32000); Alaska, Kansas, Ohio v111 probes read (OPEN-1113, OPEN-986; read-only)

Answers 411affcc and the pending KS and OH reads of db208199. From report.md, result.json, sample.tar.gz. No key or body. Revision not readable here (expect 113). Nothing launched or changed by me. Voatz untouched.

## 1. Texas `dev-probe-tx-20261201-v111`: RED, 133.8 s. The narrowed rule BROKE the transfer.
A PASS (52 sessions, 1 active: 892), B PASS, C WARN (no document links: nothing to check), **D FAIL: `TimeoutError: [Errno 110] Connection timed out`** (traceback: `scrapers/tx/bills.py` line 46 `_get_ftp_files`, `ftp.retrlines("LIST")`, `ftplib` `transfercmd`: the data connection), E WARN (no 'tx' block), I SKIP, F/G/H/J SKIP. 0 bills, 0 requests recorded, 0 response files saved.
**`ftp_data_ports`: 1 connection, 1 distinct port, min 28562, max 28562: NOT inside 29000-32000** (the first probe used 29584 to 31149). So the passive range of the Texas server is wider than that one observation: at least 28562 to 31149. Gate C is not a FAIL now only because D failed first (no sample).
This is the "if the Texas server also uses ports outside the range" case in 5462f2fc. Ramon's choice (his AWS console, not mine): put the rule back to TCP 1024-65535 (the rollback in 5462f2fc) or widen it to include 28562 (and re-probe). I changed nothing.

## 2. Alaska `dev-probe-ak-20261201-v111-100`: YELLOW, A to E and I PASS (E now PASS: an 'ak' block exists), 495.7 s
100 bills, **327 vote events**, 427 objects; 4.96 s/bill; **487 requests** made (all to akleg.gov); 20 response files saved (all `status 200`: Bill/Range, Committee/List, Bill/Detail, Journal/Pages; sizes 41,288 to 402,932 bytes). No refusal, challenge, 403/429 or timeout.
- Named voters equal counts in **309 of 327**; **counts only 18** (v110: 259 and 68); **0 unequal**.
- **Journal page-footer text glued onto a voter name: 0 rows** (v110: 14). **"St." alone: 0** ("St. Clair": 47 rows, so the split is fixed).
- 64 distinct voter strings, 10,900 vote rows. **Bare "Nelson": 189 events; "D.Nelson": 47; "G.Nelson": 47** (v110: 151 / 48 / 48). Which legislator a bare Nelson matches needs the people table (not here).
- Scraper warnings in the report: 4 "not told apart", 1 "names do not match the header", 6 "no roll call with the numbers", 1 short-title fallback (v110: 7, 1, 2, 1).
- `motion_classification` (#389) on the 327 events: `["passage"]` 101, `[]` 226. 325 distinct motion texts (the vote numbers and page are in the text): table in `notes/motion-texts-ak-v111-100-20261201.md`. Voter strings: `notes/alaska-voter-names-v111-100-bill-sample-20261201.txt` (string<TAB>rows).

## 3. Kansas `dev-probe-ks-20261201-v111-50`: YELLOW, A to E and I PASS; 50 bills in 117.1 s, **0 vote events**, 118 requests, 20 response files saved. **"No date found for action row Hearing": 0** (was 18): #388 fixed it.
## 4. Ohio `dev-probe-oh-20261201-v111-100`: YELLOW, A to D and I PASS, E WARN; 100 bills in 420.3 s (v110: 427.3 s), **65 vote events** (same as v110), **named equal counts 65 of 65**, 402 requests, 20 response files saved, 1 response skipped as over 5 MB. No warning lines.
## Also: ddp-sync rebuild (64e1aa40)
Ramon confirmed the rebuild in my session; it waits for 07:00 UTC (scorecard window) then builds and restarts once; reported when done.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
