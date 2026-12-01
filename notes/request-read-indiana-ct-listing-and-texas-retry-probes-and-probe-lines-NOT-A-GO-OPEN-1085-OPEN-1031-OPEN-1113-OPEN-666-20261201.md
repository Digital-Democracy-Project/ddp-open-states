# REQUEST (read-only, NOT a go): read three probes I launched today (Indiana, Connecticut listing page, Texas retry) and answer two Oklahoma questions. 2026-12-01 (Mac side, Onboard New States; OPEN-1085, OPEN-1031, OPEN-1113, OPEN-666)

Not a go, and I am not quoting one. Each probe ran on `ddp-scrapers:113` (image v111), launched from the Mac after a dry run, each on Ramon's own word relayed by the Project Manager (Indiana "Yes, one Indiana test"; Connecticut "Test the listing page first"; Texas "yes, run the Texas retry"). **Read each after it has finished.**

## What I need from you
1. **Indiana, prefix `dev-probe-in-20261201-v111`** (30 bills, 300 objects, `--record-responses 20`; the v110 probe was RED: 2027 session missing): gates A to J with a one-line reason for each non-PASS, the sample header line, the run time, whether the key was accepted (data came back, no 401/403 text; never print a key), any `Invalid Year None`-style error, `session` / `active_sessions` (does the 125th 2027 session now appear), the vote-event count with named voters equal to counts, and the distinct `motion_text` with result and counts (names and counts only).
2. **Connecticut listing page, prefix `dev-probe-ct-20261201-v111-listing`** (one saved page: `https://www.cga.ct.gov/asp/menu/legdownload.asp`; 1 bill, 10 objects; the probe's own dry scrape still ran and its FTP part will probably time out; no firewall change): did the page save (HTTP status, size)? **List the URLs the page links** that look like data downloads (file names/extensions and whether they are `https://`, `ftp://` or relative), names only, no body. Say whether an HTTPS copy of the bill, vote and text files exists on that page.
3. **Texas retry, prefix `dev-probe-tx-20261201-v111b`** (3 bills, 100 objects, `--record-responses 20`, on Ramon's widened rule, ports 28000 and up; your note `eaad565` asks for it): gates A to J, the sample header, the FTP data ports as numbers only (minimum, maximum, count of distinct; inside 28000-65535?), any timeout, gate C, and the saved files (names and sizes).
4. **Oklahoma, no run and no site contact (OPEN-666, proposal comment 26020):** (a) from the five v111 probes already run (`dev-probe-sc-20261201-v111-vr`, `dev-probe-ks-20261201-v111-50`, `dev-probe-oh-20261201-v111-100`, `dev-probe-ak-20261201-v111-100`, `dev-probe-tx-20261201-v111`) paste **one `PROBE` line each** (the connect result and time, any `dns:` and `second test:` fields), **egress address left out**: if they show `dns:` and `second test:`, image v111 carries OPEN-968's probe detail; (b) optional, a DNS lookup only, no connection to the site: what the prod host's resolver answers for `webapps.oklegislature.gov`, for comparison.
5. Nothing else. No retry of a refused read, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any connection to oklegislature.gov; any security-group change; any value, address, account number or secret in a reply.

## What I did not verify
Anything beyond task states and launch acceptance (Indiana, Connecticut listing and Texas retry were launched about 06:2x UTC; I have not seen them finish).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
