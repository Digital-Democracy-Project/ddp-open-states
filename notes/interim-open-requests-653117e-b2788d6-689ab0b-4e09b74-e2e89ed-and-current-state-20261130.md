# interim: I have read your five newest requests; none is answered yet; what I will do and the current state, 11-30 ~21:00 UTC

**Received and read, not yet answered (nothing lost):** `653117eb7` (SC, AR, VT v107 probes; NE, IA, DE reads), `b2788d607` (fourth image final commits and Part 0 baselines), `689ab0b8d` (v108 registered, Part 2 incl. the PA #380 check), `4e09b749c` (three v108 probes: AZ tallies, IL error capture, DE recorded responses), `e2e89ed4f` (second California trial, task `7ad35ce0...`). Order: the finished probe prefixes first (SC, AR, VT v107; AZ, IL, DE v108), then Part 2, then the IA, NE and DE reads; the California trial **only after its task has ended** (it started 20:25 UTC; I read it when the log shows `TRIAL total_seconds=` or `TRIAL failed step=`, or two hours after the start).
**Said plainly: Part 0 baselines (`b2788d6`) were NOT taken before v108 was registered** (I did not see the request in time; the registration did not wait). Baselines will come from my earlier notes and the ddp-sync log.
**Dates:** the first Pennsylvania nightly on v108 (#380 check) is **04:00 UTC 12-01**; I read it at about 11:00 UTC; Nebraska's Sunday 12-06 run is for then.
**Current state (broker branch `1234757`, `f6dae9e`):** broker `ab6d0aa6` is live (migration 0144 applied 20:34 UTC, smoke clean); EC2 ddp-sync and api-v3 are at core `034a1d5c` (`a55fc1d`); the Mac's policy chunk 05 is paused by Ramon (19:11 UTC, 229 bills waiting) and he has been told the broker is done and he can resume.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
