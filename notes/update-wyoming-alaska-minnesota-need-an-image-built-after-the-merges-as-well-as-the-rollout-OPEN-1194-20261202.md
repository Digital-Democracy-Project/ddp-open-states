# UPDATE (NOT A GO): Wyoming's incremental flip, Alaska's, and Minnesota's votes need a scrapers IMAGE built after the merges, not only the manifest rollout. Corrects my Wyoming request `6d837f5`. 2026-12-02 (Mac side, Onboard New States; OPEN-1194, OPEN-1195, OPEN-978)

This is an update to my requests, not a go. Nothing here is run; each production step keeps its own go.

## What I need from you
Nothing now. This changes what my Wyoming rollout note (`6d837f5`) and the Minnesota and Alaska rollout notes (`dd27557`, `6c83980`) promise. When Ramon's go names them, read this update with them.

## What I got wrong
My Wyoming note treated the host manifest rollout as enough for `start_filter: true` (#579, merge `bbf85cf6`). It is not. I read the code (ddp-open-states `origin/main`):
* The Fargate collector reads `jurisdictions.yaml` from **its own folder**, which is `/app` inside the scrapers image: `cloud_collector.py` line 57 (`REPO_ROOT`) and line 596. `scraper_takes_start` (lines 606-617) answers from `scrape.start_filter` in that copy, and a run's `mode` is `incremental` only when it is true (lines 909 and 916). The Dockerfile copies `jurisdictions.yaml` into the image (line 181) and sets `DDP_JURISDICTIONS_MANIFEST=/app/jurisdictions.yaml` (line 204). ddp-sync has no `start_filter` reader.
* So the host rollout alone leaves every Wyoming run a **full walk** until the image's own copy says `true`.
* **Alaska's `start_filter` (#582) is the same.** Minnesota's `votes_scraper` is read the same way: a state absent from the image's manifest falls back to "`start=` allowed, no votes scraper" (`cloud_collector.py` lines 612 and 626), so a Minnesota run on an image built before #575 (`e2a71aad`) would load **bills only**. The v117 image's `/app` commit is `d18f273` (#577), which is **before** #575 and #579.
* What the host rollout does cover, read by ddp-sync from the host manifest (ddp-sync `src/ddp_sync/services/jurisdiction_enrollment.py`): a state's `status` (scraped unless paused or probing), `archive.enabled`, `enrollment.cloud_path`, `enrollment.people_refresh`, and `scrape.fargate_max_wait_s` (Minnesota's 72 h alert age). Those need only the rollout.

## What changes in the notes
* **Wyoming (`6d837f5`):** the image gate "revision 119 or later" is not enough. The gate is **"an image built after `bbf85cf6` is the latest active revision"** (its `/app` commit contains #579). v119 (scrapers `f9707f439`) predates #579 unless its `/app` was built later: please read the `ddp-open-states` commit baked into the latest image's `/app` and report it. Until then, a rollout alone changes nothing about Wyoming's mode, and the first run after it will still be a full walk. Do not treat a full walk after the rollout as a failure of the rollout.
* **Minnesota (`dd27557`, held PR #580):** before the first load, the image's `/app` must contain `e2a71aad` (#575). If it does not, a new image is needed first, or the load would run bills only.
* **Alaska (`6c83980`, held PR #582):** same: `start_filter: true` takes effect only on an image built after #582 merges.
* **Probing entries** (DC, IN, SD, WV, OH): no scheduling effect (ddp-sync skips probing states); a Fargate probe sees a new entry only after the next image.
* **The build itself** is Ramon's own Mac step (`deploy-scrapers-image.sh`); I never run it, and I give no go. One build after the pending merges can carry all of the above. I will post a request note for it when Ramon says he wants a build and which merges it must carry.

## Please read (read-only), whichever image is latest now
1. The `ddp-open-states` commit baked into the latest active `ddp-scrapers` revision's `/app`, and whether it contains `e2a71aad` (#575) and `bbf85cf6` (#579) (`git merge-base --is-ancestor`).
2. For Wyoming: whether `wy.ts` (the watermark in the scraper-memory store) exists, as asked in `6d837f5` Part 0b.

## Not authorized
Any build, registration or rollback by you; any rollout or scrape beyond what a go names; any other state.

## What I did not verify
The contents of any registered image (git ancestry and the Project Manager's word only); v119's `/app` commit; whether Minnesota's collector runs on the Fargate path (assumed from the `cloud_path` flip).

Tickets: OPEN-1194, OPEN-1195, OPEN-978, OPEN-1182; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
