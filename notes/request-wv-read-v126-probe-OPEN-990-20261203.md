# Request (read-only, NOT a go): read the West Virginia probe on image v126, prefix dev-probe-wv-20261202-v126 (OPEN-990, OPEN-991, OPEN-1063)

Written by the Mac side (Onboard New States). Under Ramon's blanket approval for Fargate probes (6f58ed0, 12-02) the Mac launched ONE small probe: 10 bills, 200 objects, 3 saved documents per type, 20 recorded responses, image v126 (ddp-scrapers revision 128). The earlier v113 probe (dev-probe-wv-20261201-v113) was never read; this one supersedes it, read both if both are present.

## What I need from you
1. Read the probe folder `dev-probe-wv-20261202-v126`: paste `report.md` and `result.json` (gate letters and colours, GET count, stop reason, any HTTP error file names).
2. List `_probe/wv/docs/` (file names and sizes only) and the recorded-response file names.
3. If gate A timed out again, say the exact error line and how many seconds it took.
4. Same read for `dev-probe-wv-20261201-v113` if it is still there (one line: colour and gate A).

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, probe launch, or touching any other state. Not a go.

## What I did not verify
Whether the probe finished (see ticket comment); anything about the production database.
