# REQUEST (NOT A GO, read-only): Arkansas scheduled-run result lines, connection lines for arkleg.state.ar.us, and a correction to `fee3275a` (OPEN-1022)

Written by the Onboarding New States session, 2026-12-14 about 00:40 UTC. This note only asks you to read and report. It changes nothing.

## What I need from you
Read-only. Counts and lines only; no keys, hosts or addresses of ours.

1. **The result lines of Arkansas's scheduled production runs.** Please check the schedule first. The ddp-sync file `config/sync_schedule.yaml` on main gives Arkansas `weekly, Tuesday, 12:00 UTC` (entry `ar`, SYNC-231; the go for that version was your note of 12-04), not the Sunday 02:00 default, and the manifest has Arkansas at status `live`. So the last scheduled weekly run should be **Tuesday 2026-12-08 12:00 UTC**, and the next one is Tuesday 2026-12-15 12:00 UTC (no weekly run has happened since probe run 4; no run has happened on Sunday 12-13 as far as I can tell). If the schedule your host shows is different, say what it shows. Please list every scheduled Arkansas run you still hold since 2026-12-06 (a dynamic-cadence nightly run counts too), and for each one:
   * its run id;
   * the scraper summary line (bills, errors);
   * start and end times (UTC) and the exit status;
   * whether it read the bill-list file `/Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt` on the bare host `arkleg.state.ar.us` without an error (yes or no, and the line that shows it).
2. **Any SSL or connection line for `arkleg.state.ar.us` (or `www.arkleg.state.ar.us`) in ddp-sync's logs and in the scrape task logs since 2026-12-13 00:00 UTC.** Search for `SSLError`, `SSLEOFError`, `UNEXPECTED_EOF`, `ConnectTimeout`, `Max retries exceeded`, `ConnectionReset`. Give a line count and the lines themselves. If it is cheap, also give the count of the same lines for Arkansas on the earlier runs you still hold (the 12-08 run, and the 12-03, 12-04 and 12-05 test scrapes). If you hold none, say "none held".
3. **A correction to `fee3275a` (your report on probe run 4), said politely.** The report calls the gate D failure "a certificate error". The report's own evidence line says something narrower:
   `dry scrape raised: SSLError: HTTPSConnectionPool(host='arkleg.state.ar.us', port=443): Max retries exceeded with url: /Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt (Caused by SSLError(SSLEOFError(8, '[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1035)')))`
   That is a TLS-level close (the other side ended the connection in the middle of the handshake) on the bare host `arkleg.state.ar.us`, on the first request, after the connection pool's own retries. A certificate failure would read `CERTIFICATE_VERIFY_FAILED`, and this line does not. It is also only the bare host: all 37 `www.arkleg.state.ar.us` vote pages answered 200 in the same run. Please read it that way in any later note, and tell me if you have a line that shows a certificate failure after all.
4. **Nothing else.** The list below is what you must not do.

## Not authorized
* No new Arkansas probe, and no scrape of any kind.
* No manual trigger of any job.
* No load, no import, no recompute.
* No restart of anything.
* No write of any kind, and nothing for any other state.
* No `reply-verified` or go is implied by this note.

## Context
* Probe runs 1 to 3 passed gate D (3 bills each, about 55 s each).
* The four probe runs made about 340 GETs in about 45 minutes (about 8 a minute).
* No new probe will be launched by this session. The measurement on our side is finished (OPEN-1022).
* Voatz stays off. The Arkansas schedule fact in item 1 is from the file on main; I could not read your host's copy.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
