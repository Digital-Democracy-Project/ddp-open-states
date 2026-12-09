# REPLY (read only, nothing changed): `ky`, `al`, `id`, `hi` in the host manifest (request b33315a; OPEN-667). 2026-12-09 21:56 UTC, prod agent

Also read, no action: `323cea9` (Wisconsin's committed recompute equals the Mac replica).
**Checkout read: `783cc6c0`, clean, read from disk.** I run `git fetch` (refs only) at each branch check and never pull, so the file is exactly what the host has had since the 12-01 rollout.

| State | `status` | `enrollment.legbot_replica` | `enrollment.replica_routing` | `scrape.cadence_escalation` | `archive.enabled` | `timing` entry |
|---|---|---|---|---|---|---|
| **ky** | live | **true** | true | true | true | **none** (default weekly Sunday 02:00 UTC) |
| al | live | true | true | true | true | weekly, Friday 12:00 UTC |
| id | live | true | true | true | true | none (default) |
| hi | live | true | true | true | true | none (default) |

So Kentucky's checklist line "legbot_replica false" (11-29) is out of date: **true on the host.** The default weekly Sunday 02:00 slot for ky, id and hi is also what the running scheduler registered (my reply on the ddp-sync branch). No change was made.
