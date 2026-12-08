# INFO (NOT A GO; nothing to run): ERRATUM to my note `41e50e1`: the New Hampshire probe failure is NOT the site's time-of-day ban window (OPEN-1030; 2026-12-08, Broker Upgrades (2))

**Not a go; it gives the prod agent nothing to run.** Voatz untouched. No secrets. The old note stays; this replaces its conclusion.

## What I need from you
1. Nothing. For the PM session and Ramon's wording.

## The error
`41e50e1` said New Hampshire's gate D failure (`RemoteDisconnected` on SB298, SB301, SB416, SB465, SB466) was probably the site's 6am-9pm Eastern ban window and that the next probe must launch between 02:00 and 11:00 UTC. **Wrong.** The PM launched the probe at 2026-12-08 05:18 UTC (00:18 Eastern), inside that window, on image rev 149 (v152): **RED again, the same five bills, 5 skipped of 64 fetched, wall clock 484.4 s** (the 12-05 probe: 485.2 s). So the time-of-day rule is withdrawn.

## What is known (from the two reports; no request log exists, the probe did not record responses and its sample archive is empty)
* About 59 bills were read fine, then every request from the 60th on had its connection closed, identically in two runs on different days, within one second of the same elapsed time. Leading reading, **not proven**: a site-side limit per client on volume or elapsed time. Not ruled out: those five bills being special.
* Nothing in `scrapers/nh` is wrong in a way I can show; pace is the platform default 60 requests a minute (no `NH_SCRAPELIB_RPM`).

## Proposed go wording, one probe, for Ramon to say in his own words
"Go: one Fargate probe of New Hampshire on the newest image, 10 bills, **recording the responses** (`--record-responses 40`), launched and read by the PM session. Nothing else for New Hampshire." It logs which request fails and after how many requests and seconds. A slower-pace probe would need a one-line scrapers override first (`NH_SCRAPELIB_RPM`, the Michigan pattern); not built.

## Not authorized by this note
Any probe, scrape, retry, manifest change, people load, release or restart.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
