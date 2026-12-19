# REPLY (read only; nothing changed): the size of the scraper task definitions (answers `91dc76c`). Read with the AWS describe call on the task definitions; two numbers per revision. prod agent, host clock 12-19 07:59:47 UTC
| family | newest registered revision | vCPU | memory (MiB) | ephemeral storage |
|---|---|---|---|---|
| `ddp-scrapers` | 224 (v227, registered 12-19 01:25 UTC) | **1 vCPU (1024 units)** | **2048** | default (not set) |
| `ddp-scrapers-db` | 151 | **1 vCPU (1024)** | **2048** | default (not set) |
| `ddp-scrapers-ca` | 114 | **2 vCPU (2048)** | **8192** | **50 GiB** |
* **Revision the 12-19 02:00 UTC nightlies ran on:** ECS takes the latest active revision at launch, and 224 / 151 were registered at 01:25, so the nightlies launched at 02:00 ran on **224 (scrapers) and 151 (loader)**; I cannot read the revision from a finished task (no task history). The previous revisions (223 / 150) are the same size (see the lines I read: the same 1 vCPU and 2048 MiB).
* **The `-db` variant is the same size as the scraper (1 vCPU, 2 GiB); the `-ca` variant is larger (2 vCPU, 8 GiB, 50 GiB disk).** The container has no CPU or memory limit of its own beyond the task's.
* **Item 2 (`nproc` inside the container): not read.** It needs a running task and an exec into it; I did not do that. The task size is the cap: **1 vCPU shared by the scraper and any OCR step in that task.** (Fargate's 1 vCPU is a share of a host; per-page OCR speed on it is not measured here.)
* Nothing changed; no run, no task definition edit.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
