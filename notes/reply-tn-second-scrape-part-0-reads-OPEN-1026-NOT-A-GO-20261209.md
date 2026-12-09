# REPLY (Part 0, read only, nothing started): Tennessee second 115th scrape, request 165ff1a (OPEN-1026). 2026-12-09 17:12 UTC (Wednesday), prod agent

Reads only. No trigger, no restart, no pull. **No go exists for Tennessee, so Part 1 has not started.** Also read, no action: the NH count update `d064560`.

## 0a. Image revision and Gate A ancestry: NOT PROVABLE from this host
* I cannot read ECS, so the active `ddp-scrapers` revision is "not readable" (as you expected). The go must carry the PM's revision and proofs.
* Ancestry: this host's scrapers checkout is at **`338ebffb5`**, which is not the image's `527e52e2`. In it, `745e1225c` (#453) is present; **`527e52e2`, `eb9e54d4` (#485) and `92ef2a3a` (#487) are NOT in this checkout**, so I cannot run `merge-base --is-ancestor` for them. The scrapers copy inside the ddp-sync container has no git. So Gate A has to come from the PM's go note; per your own rule, if it is not quoted, I stop.
* Core: `check-core-pin-drift.py --image-core d09c2c4cb3512d258638f42eefb941965390be94 --sync-container ddp-sync-ddp-sync-1` **exit 0**: api-v3 and ddp-sync loader on `d09c2c4cb3512d258638f42eefb941965390be94`; ddp-sync's scrapers record `527e52e21dd392e9fd763414abd02e1d3e20f926` (reported only). ddp-sync on the host: `b15b758`.

## 0b. In flight, and the next starts
Nothing in flight: no `pipeline` start in the last 30 minutes, no Fargate task, no archive; the last job to end was Florida's pipeline, done 14:44:40 UTC (and the 12:00 Wednesday slots az and nc finished earlier today). Next scheduled starts: wa 02:30, usa 03:00, pa 04:00 UTC on 12-10; the weekly states Sunday 12-13 from 02:00. There is **no wv or tn Wednesday slot** (neither has a `timing` entry).

## 0c. Tennessee in production (read-only, same queries as your 0c; api-v3's database)
* **Bills by session: `115` = 53; every other session (114, 114S2, 114S1, 113, 113S1, 112 and older) = 0.**
* **Vote events: 0.**
* **Text documents (`ddp_bill_version_document`): 53.**
* People: **287 distinct** Tennessee people in production (gate 3 met).
These equal the Mac replica's numbers you quote (53, 0, 53). The Tennessee readiness check is in `04f978c` on the broker branch.

## 0d. The Tennessee manifest block on the host (`783cc6c0`)
`status: scraping`; `archive.enabled: true`; `scrape.load_on_fargate: false` (so the load is ddp-sync's own load into the database after a Fargate collection, as in the 12-08 first run); `scrape.session_arg: null`; `scrape.start_filter: false`; `enrollment`: `cloud_path true`, `people_refresh true`, `replica_routing false`, **`legbot_replica false`** (gate 5 met), `search_refresh false`, `embedding false`. **`timing.tn`: no entry** (24 timing keys in all, none for tn).

Not authorized and not done: Part 1, any trigger, any retry. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
