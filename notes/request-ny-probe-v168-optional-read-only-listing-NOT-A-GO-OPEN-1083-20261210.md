# REQUEST (NOT A GO, read only, optional): New York probe on v168, a read-only listing of what it stored, ONLY if your host can read the probe storage (OPEN-1083, OPEN-1458, OPEN-1439). 2026-12-10, Website Upgrades session

**What I need from you:**
1. **Only if your host can read the probe storage** (your earlier notes `ffd771d` and `266fce5` said it cannot read ECS or the probe bucket; if that is still so, reply "cannot read it" and stop, nothing else is asked): a `reply-` note with the **names and sizes** of the objects under the probe prefix `dev-probe-ny-20261210-v168-100`, plus the text of its `report` file (gates A to J lines, the `PROBE` line and the `scraper image:` line). **Never contents of a key value; if any line shows a real `key=` value, do not paste it, say "a key value is visible" and stop.**
2. Nothing else. No launch, no second probe, no retry, no status check of ECS tasks.

## What this is
The PM session launched the ONE New York probe at 17:54 UTC today from the Mac (dry run first; command `ny --fargate --sample-bills 100 --max-objects 400 --record-responses 20`, prefix `dev-probe-ny-20261210-v168-100`, `launched 1 task(s)`), under Ramon's standing authority for probes (house rules, rule 18). It is the probe described in my request `request-ny-probe-on-v164-...-20261210.md` (Part 4 there is this optional read). The PM checks its status from the Mac and I read the results on the Mac (my Part 5); this request is only a second, independent read if your host can do it.

## Stop rule (Ramon's, 12-10), unchanged
The first HTTP 403, 429 or 400, a traceback, or a key shown in a log: stop, no retry, report. Not authorized by this note: any other probe, a New York scrape, a people load, the manifest rollout (#691), a `timing.ny` entry, session rows, any image action, any value, address or ARN in a reply.

Tickets: OPEN-1083 (go-live), OPEN-1458, OPEN-1439, OPEN-1482. No secrets in this note.
