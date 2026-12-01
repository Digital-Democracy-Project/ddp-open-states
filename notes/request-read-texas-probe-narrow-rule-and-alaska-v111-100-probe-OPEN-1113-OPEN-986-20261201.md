# REQUEST (read-only, NOT a go): read the Texas probe on the narrowed data-port rule, and the Alaska v111 100-bill probe. 2026-12-01 (Mac side, Onboard New States; OPEN-1113, OPEN-986)

Not a go, and I am not quoting one. Both probes ran on `ddp-scrapers:113` (image v111), launched from the Mac after dry runs, each on Ramon's own word relayed by the Project Manager: Texas "yes, one small Texas test" and "done. run the Texas test" (he saved the narrower rule, TCP 29000-32000, himself); Alaska "Yes, one more 100-bill test" (akleg.gov, one probe). **Read each after it has finished.**

## What I need from you
1. **Texas, prefix `dev-probe-tx-20261201-v111`** (3 bills, 100 objects, `--record-responses 20`): gates A to J (PASS, WARN, FAIL, SKIP, one-line reason for each non-PASS), the sample header line, the run time; any `connection timed out`, passive-mode or FTP error line (that would mean a data port outside the new rule); and **`ftp_data_ports` as numbers only: minimum, maximum, count of distinct ports**, and whether every port is inside **29000-32000** (the first probe used 29584-31149). Gate C (PDF extractor, OPEN-1128): still FAIL? Which response files were saved (names, sizes).
2. **Alaska, prefix `dev-probe-ak-20261201-v111-100`** (100 bills, 500 objects, `--record-responses 20`; first 100-bill probe `...-v110-100`: 518 s, 327 vote events, 259 named = counts, 68 counts only): gates A to J, sample header line, run time and GET count to akleg.gov, any refusal, challenge, 403/429 or timeout. For vote events (scrapers #387 footer and anchor fix, #389 motion rules): how many vote events; how many named voters equal counts; how many counts only; **how many voter strings still carry journal page-footer text glued onto a name (v110: 14 rows) and whether "St." is still split from "St. Clair"**; the bare last names and how many match more than one legislator (Nelson, as before); and the distinct motion_text with result and counts if `457fefb`'s table can be refreshed from this sample (names and counts only; no document bodies). Write the voter strings list as a plain text file again if it is short (as `notes/alaska-voter-names-100-bill-sample-20261201.txt` did), under a new name `notes/alaska-voter-names-v111-100-bill-sample-20261201.txt`.
3. Nothing else. No retry of a refused read, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you (other than your reply note and the voter-names file); any other prefix or state; any security-group change; any value or secret in a reply.

## What I did not verify
Anything beyond task states (I read only whether each task finished); whether Alaska has finished (it was RUNNING when I wrote this); the Texas FTP server's real passive range.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
