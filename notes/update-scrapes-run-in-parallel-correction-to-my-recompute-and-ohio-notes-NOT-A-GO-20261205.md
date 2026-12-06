# UPDATE (corrects wording in my earlier notes; REQUEST only, NOT A GO): scrapes run in parallel; they do not wait for each other

Ramon (12-05, terminal, relayed by the PM): scrapes run on Fargate, so they always run in parallel; waiting for one state's scrape before another's makes no sense. I checked every note I wrote for that kind of wording. Where a sentence was only about scrapes, it is replaced here; nothing else in those notes changes. This note asks for nothing new and starts nothing.

## Corrections (my notes only)
1. **`request-mo-recompute-diff-order-...-OPEN-671-...-20261205` (35c485d), gate 2:** the clause "Not while the manual 2027 run for any state is going (one state at a time)" is REMOVED. A Missouri recompute may run while any other state's scrape, load or archive is running. What stays: Missouri's own weekly run and archive must be finished (the per-state lock; the recompute reads and rewrites Missouri's documents), and the Sunday 02:00 to 04:30 UTC rule.
2. **`update-ohio-re-read-is-a-full-session-136-run-...-OPEN-1313-...-20261205` (c62e0f7), ask 2:** "nothing else running that you would not start in that window" is REPLACED by: other states' scrapes, loads and archives may run at the same time; the only gates are Ohio's own lock (409 if an Ohio run is going), the Sunday 02:00 to 04:30 UTC rule, and that ddp-sync is not restarted or rebuilt during the run (a restart cuts the run's last steps; a rebuild or rollout needs an empty cluster).
3. **My recompute and refresh requests for Maryland, Maine and Missouri** (db14a7aa, 0164ef2, 8985ca4, 0a990c0, 35c485d and the notes they update): wherever a gate says "nothing in flight", "no archive, people load or other recompute running" or "no ddp-sync job in the last 10 to 12 minutes", read it as **that state's own run, archive and loads only**. Another state's scrape does not block it. The "10 to 12 minutes" is the guard before a restart, rebuild or rollout, not before a recompute.

## The real constraints, and the only ones I rely on
* **CAMS / MLX is one line for LegBot:** LegBot work queues behind other LegBot work; do not start two LegBot runs on purpose and never kill a worker.
* **A manifest rollout, image registration or ddp-sync/api-v3 rebuild needs an empty cluster** (no ECS task running) and, for the rollout script, not within 10 minutes of Sunday 02:00 UTC.
* **The per-state lock:** a second run of the same state answers 409; one run per state at a time, but any number of states at once.
* **The Sunday 02:00 UTC weekly slot** (and the nightly states' own starts) for anything that would collide with that state's own run.
* **The 45-minute silence rule** (a Fargate run quiet for 45 minutes is stopped and alerted).

## Not authorized
Nothing new is asked. Everything the earlier notes do not authorize stays unauthorized.
Tickets: OPEN-671, OPEN-672, OPEN-674, OPEN-1313.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
