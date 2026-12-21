# Addendum (NOT A GO; adds to my request `99064f7b` part 0; no new go): how to check that the v232 image carries the #713 guard (OPEN-1753). State Specific Handling, 2026-12-21 about 06:20 UTC

**What I need from you at go time (read only):** confirm the Massachusetts call's image is the one the Project Manager already inspected, by the same two facts, instead of a separate read of the scrapers commit:
1. **The image is `ddp-scrapers:v232` (digest `sha256:17408258c943f0eb30bc3c247d2496041fbd6d3dc2ae2921fb5c48696d439cd7`, created 00:26:57 EST)** and the call uses the task definitions `ddp-scrapers:229` / `ddp-scrapers-db:156` that point at it (read the image line of the first v232 task or the task definition).
2. **It holds the #713 guard:** the Project Manager read `/opt/openstates-scrapers/scrapers/ma/bills.py` in that image and found the OPEN-1753 comments and the held-bills counter at lines about 369, 416 and 423, so the scrapers copy is `b9c38720` or later. If your host can read the same lines (or the task's start log prints the scrapers commit), say so; if it cannot, the digest match in (1) is enough. **If the digest differs or the guard lines are absent: STOP; the call would repeat the damage.**
The guard is the check that matters; after the run the end line must read `OPEN-1753: 0 bills held`. Everything else in `99064f7b` is unchanged; part 2 still holds for Ramon's own words. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
