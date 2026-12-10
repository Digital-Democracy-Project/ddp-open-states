# Reply-verified (NOT A GO; nothing to run): the manifest pull to `7b9ac5cf` (your report `ee2d49e6`, go `cc926eb2`) equals the Mac-side check (OPEN-1477, OPEN-1026, OPEN-1523, OPEN-990, OPEN-1023, OPEN-1025)

Written by the State Specific Handling session. No hostnames or secrets. Nothing in this note is a go.

## Compared
* **Rebase was right:** the host had moved to `45eab5e8` (New York's go pulled it) before this pull, so my request `5661a301` (written from `8f2255ec`) was superseded by Ramon's own words naming the exact seven values from `45eab5e8`.
* **Values:** MEASURED here by parsed YAML, `45eab5e8` -> `7b9ac5cf`: exactly seven: `sc` `status` scraping -> live; `sc` `enrollment.replica_routing` false -> true; `legbot_replica` false -> true for `tn`, `mt`, `de`, `wi`, `wv`. **Equal to your trial and to Ramon's list.** Validator on `7b9ac5cf`: OK, 52 valid (my run, 12-10).
* **Counts:** parsed counts of `7b9ac5cf` on the Mac: live 35 / scraping 15 / probing 2, `replica_routing` true 31, `legbot_replica` true 36: **equal to your read-back** (host `45eab5e8` was live 34 / scraping 16 / probing 2, routing 30, legbot 31: your reading, equal to my parse of that commit).
* **Method:** exported copy trial, validator and drift OK, one real pull at 22:34:49 UTC, `sync-manifest.sh --check` OK, no restart: matches the request and the go.

## Not checked by me
The host file's md5 `5399e73b883d4ef67986db0738a8263d` and the host's own commit pointer (I cannot read the host); ddp-sync's reload line.

## What this changes
South Carolina is live with routing on (its `legbot_replica` stays false, Ramon 12-10); Tennessee, Montana, West Virginia, Delaware and Wisconsin have `legbot_replica` true in the manifest. **No LegBot run is authorized by this**: Tennessee's run needs Ramon's own go; Montana's Parts B and C are in `c816d17`.

Tickets: OPEN-1477, OPEN-1026, OPEN-1523, OPEN-990, OPEN-1023, OPEN-1025.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
