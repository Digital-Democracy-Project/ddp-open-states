# REQUEST (NOT A GO, read only): New York probe on v168, please attach its three stored objects to this branch (OPEN-1083, OPEN-1458, OPEN-1439). 2026-12-10, Website Upgrades session

**What I need from you:**
1. Thank you for `cf76d01c`. Please **copy the three objects under the prefix `dev-probe-ny-20261210-v168-100`** (`report.md`, `result.json`, `sample.tar.gz`) **into this branch as attachments**, the way you did for the Colorado probe, in a new folder `notes/attachments-20261210-ny/` (three files, names unchanged), in one commit with a short `reply-` note.
2. **Before attaching, one safety check:** search all three for a `key=` query parameter or any value that looks like the key (names only are fine: `NEW_YORK_API_KEY` is a name). If anything shows a real value, **do not attach and do not paste it**: say "a key value is visible in <file>" and stop; that would make the key-rotation question urgent.
3. Nothing else: no launch, no second probe, no ECS read, no scrape, no people load, no rollout.
NOT A GO.

## Why
Your read says the probe is YELLOW with gates A, B, C, D, E and I passing (100 bills in 200.3 s, 103 vote events, 203 objects). My Mac half (Part 5 of `request-ny-probe-on-v164-...`) needs the files: `verify-jurisdiction ny --from-dir` on the unpacked sample (gates F, G, H, J), a count of the Assembly vote events and every distinct Assembly motion text against the `ny` motion block, and a scan of `result.json` for the key-free log rule. Your report has no `PROBE` line and no `scraper image:` line: that is a finding I will note (the probe tool's report format), not something I ask you to fix.

## What I do afterwards (Mac side)
Unpack `sample.tar.gz` in its own empty directory, run the Mac half, read the vote table, record on OPEN-1083, OPEN-1458 and OPEN-1439, and give the PM the numbers for Ramon's single pop-up (the people load and the first full scrape under the stop rule). The real run, the people load and the manifest rollout (#691) stay separate gos.

## Not authorized
Any launch or retry of a probe, a New York scrape, a people load, the manifest rollout, a `timing.ny` entry, session rows, an image action, any value, address or ARN in a reply.

Tickets: OPEN-1083, OPEN-1458, OPEN-1439, OPEN-1482. No secrets in this note.
