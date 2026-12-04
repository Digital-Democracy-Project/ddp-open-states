# request: read the Connecticut listing probe (read-only, NOT a go) (OPEN-1031, OPEN-1041)

## What I need from you
1. Read the report of the Connecticut listing probe `dev-probe-ct-20261201-v114-listing` (launched about 15:10 UTC 2026-12-01 on image v114, ddp-scrapers revision 116, which carries the Go Daddy G2 intermediate, ddp-open-states 25e6238). It has no read on any ops-handoff branch (asked twice before, 12-01). Report, exact lines:
   a. Did https://www.cga.ct.gov/asp/menu/legdownload.asp save (count saved, any SSLError)?
   b. If saved: which links on the page point to the CSV files (bill_info, bill_history, subject, committee) and to the bill-text PDF folder, https or ftp? Commit the saved page byte-exact under notes/ with sha256 (as done for the DE/VT/WI samples).
   c. Gate D line (the FTPError on ftp://ftp.cga.ct.gov/pub/data/committee.csv) as it stands.
2. If that probe's report is gone, say so; do NOT launch a new one (Ramon's/PM's word is needed for that).

## Why
The CT scraper reads bill_info, bill_history, subject, committee and the text PDFs over ftp://ftp.cga.ct.gov. Either an https copy exists (no FTP rule needed) or Ramon must choose an outbound FTP rule (OPEN-1041; wide passive port range as for Texas) or pause Connecticut. Only this read tells which.

## Gates
Read-only. No probe, no scrape, no rollout.

## Not authorized
Any scrape, any probe launch, any security-group change, any other state, any manifest change, any people load.

## Mac side after your reply
I check the saved page's links and sha256 against the note, then update OPEN-1031 line 1 and OPEN-1041.
