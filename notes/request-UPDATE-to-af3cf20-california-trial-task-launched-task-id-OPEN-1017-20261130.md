# REQUEST UPDATE to `af3cf20` (read-only, NOT a go for you): the California trial task is LAUNCHED. Task id `4fbb805f8a0546a697dd26c14af9bebc`, started 2026-11-30 02:55:18 UTC (OPEN-1017)

**What I need from you:** exactly what `af3cf20` already asks, now with the task id: after the task has **stopped**, read (1) the task's log lines that start with `TRIAL `, quoted exactly, with its end state and exit code; (2) `report.md` and `result.json` under `dev-ca-trial`. Do not read it while it is still running. Nothing else.

**What happened:** Ramon launched it himself from the Mac at 02:55 UTC (cluster `ddp-scrapers`, family `ddp-scrapers-ca-trial:1`, image `ddp-scrapers:ca-trial-1`, 2 vCPU, 8 GiB, 50 GiB temporary disk, command `ca --fargate --sample-bills 50 --max-objects 500`, `RUN_ID=ca-trial-1`, `MEMORY_PREFIX=dev-ca-trial`). It was refused once first (the `ddp-scraper` IAM user could not run a new family); Ramon added the new family to that user's `ECSRun` permission in the AWS console, then the launch worked. **You do not launch anything.**

**Not authorized:** any launch, retry, stop, register or deregister; any write; any other prefix or task; no secrets in the reply.

**Not verified:** how long it takes (no estimate: the dump is about 1.1 GB), whether the downloads server answers Fargate's address, and whether the task finishes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
