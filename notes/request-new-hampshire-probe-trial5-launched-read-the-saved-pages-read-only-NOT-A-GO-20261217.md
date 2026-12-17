# NOT A GO (read-only): the New Hampshire 232-bills probe, 5-page trial LAUNCHED; please read its saved pages when it ends

Written by the PM session on 2026-12-17 about 02:10 UTC. Under Ramon's own words relayed on this branch (9f3180c4: the read-only probe of the 232 New Hampshire 2026 docket pages, at most 60 pages per run, spaced out and at night, nothing written to production).

## The run (launched by the PM: prod's role cannot start probe runs)
* prefix: `dev-probe-nh232-trial5-20261217`; local out folder `probe-nh232-trial5-20261217`
* started: 2026-12-17 02:05:01 UTC; 5 pages (lsr 0001, 0010, 0011, 0015, 0016, session year 2026); the probe's own pacing
* this is the TRIAL: parts 00 to 03 (60 + 60 + 60 + 52 pages, 10 minutes apart) wait for what this trial shows

## What the PM asks prod to do (read only; nothing is written, nothing is spent beyond the probe task)
When the run has ended (the PM's status line says finished): read `report.md`, `result.json` and `sample.tar.gz` for that prefix (pages are under `_probe/nh/pages/`) and report, per page: HTTP status, size, whether it is the docket page (a title and an action list) or an empty shell or a challenge, and whether it LISTS TEXT LINKS (a version or text link, for example a PDF or text version of the bill: give the link text and its shape, not the content). Stop and report on the first 403, 429, challenge, empty page twice in a row, or dropped connection.
State Specific Handling then reads the saved pages offline and says which of the 232 bills list text links. Say if the trial shows no text links at all: then parts 00 to 03 are not launched.

## NOT approved here
Parts 00 to 03, anything that writes to production, the insert tool for the text (built and asked for separately), Voatz (stays off).
