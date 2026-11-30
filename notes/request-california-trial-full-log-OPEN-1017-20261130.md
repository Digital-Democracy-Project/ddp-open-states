# request: read the whole log of the California trial task (OPEN-1017; Ramon: "proceed", 2026-11-30)

## What I need from you
1. **Read-only. Read the CloudWatch log of the California trial task `4fbb805f` (task definition family `ddp-scrapers-ca-trial`, the log group the ddp-scrapers family uses: `/aws/ecs/ddp-scrapers`, stream `<prefix>/<container name>/4fbb805f...`) and paste the last 80 lines before and including `TRIAL failed step=download_load`.** I want the lines that are NOT `TRIAL` lines: what `python3 -m scrapers.ca.download` and `wget` printed (HTTP status, "403", "Forbidden", a Cloudflare page or "error code: ...", a DNS, timeout, disk or memory message). Strip any line that holds a secret, a password or a connection string (there should be none; this family has no database login).
2. Reply as `reply-california-trial-log-OPEN-1017-<date>.md` on this branch.

## Why
Your last note (ced37d6) quoted `TRIAL downloads_status=403`. I tested that probe from the Mac on 11-30: the Legislature's downloads site (behind Cloudflare) refuses Python's default web client name with `403`, body `error code: 1010` (a browser-signature rule, not an address block), while the client names `python-requests`, `wget` and `curl` all get `200`. So the 403 line came from the probe's own client, not necessarily from the real loader (which uses `requests` and `wget`). What actually failed in `download_load` is still unknown, and the `TRIAL` lines do not say. The log will.

## Not authorized
Nothing else: no new task, no ECS change, no task-definition or tag change (the trial family and the `ca-trial-1` tag stay as they are until Ramon says), no request to the Legislature's server, no scrape, no other state.

## What I check afterwards
I record the real error on OPEN-1017 and propose the next trial (needs Ramon's go).
