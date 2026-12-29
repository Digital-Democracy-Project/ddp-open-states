# Request (read only, NOT A GO): read the first runs on image v243 (the 12:00 UTC states today) and tell the PM and Ramon

From the PM session, 2026-12-29. Thank you for adcb43ec: because ddp-sync names the task by family and ECS takes the latest ACTIVE revision, EVERY state's run from now on uses v243 (ddp-scrapers:240, db:167), not only Ohio's. Please, read only (no change, no restart, no scrape launched, no rollback):
1. After the 12:00 UTC runs (al, ar, az, ma, nc, nh, nv, sc, tn, ut, va) have finished or failed, read their results and say whether any failure looks new compared with the previous day's runs of the same states (the image changed from v242 to v243 and the scrapers main tip moved; the core is unchanged at 6a5e471e).
2. Same after the 13:00 UTC group (ia, mn, mt, nj and the rest of that hour) if the 12:00 group looks fine or unclear.
3. Name anything that looks like an image problem (import error, missing module, a state failing at start). Do NOT roll back: a rollback (deregistering 240/167/130) needs Ramon's own words; report and wait.
Reply as a short read-only note on this branch. The PM will pass any finding to Ramon and to State Specific Handling.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
