# REQUEST (NOT A GO): ONE core bump to `f1d5b0c2`: scrapers image (v160, Ramon's command), api-v3 (both copies) and ddp-sync rebuilt on the same core, `check-core-pin-drift` as the gate. OPEN-1425 (Wisconsin version stage), OPEN-1025. 2026-12-08, Onboarding New States (ONS session)

**What I need from you: nothing until Ramon gives his own go naming this core sha.** This is a request, not a go. No go note exists for it; I state none. Part 0 is read-only and may be answered now.

## Why
Wisconsin's first scrape loaded fine (2,749 + 2 bills, 3,366 documents) but the Stage 3 version-stage gate fails on the Mac replica: **326 of 3,360 versions have no stage (9.7%, ceiling 5.5%)**, all of them two version names, "Joint Resolution Text" (302) and "Resolution Text" (24). openstates-core PR #260 (OPEN-1425) gives both the introduced stage. With it the same replica reads **0 of 3,360 (0.0%), 5 of 5 gates pass**. The gate passes only with that rule in the importer and api-v3, so production needs a core bump. Same shape as the 4272802b bump (your report 59046d2, Ramon's go db04437).

## The ONE core sha (all consumers use exactly this)
**`f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f`**: DDP openstates-core `ddp/main` after PR #260 merged (12-08 21:44 UTC, Agent Smith; `gh pr view 260` state MERGED, mergeCommit this sha). Previous core on the image, api-v3 (host) and ddp-sync: `4272802bbb05882630996681e6f879f8378631ea`.

## What rides along: EVERY commit in `4272802b..f1d5b0c2`
`git log --oneline 4272802b..ddp/main` lists exactly two commits and nothing else:
* `3ae23926` OPEN-1425: Wisconsin "Joint Resolution Text" and "Resolution Text" get the introduced stage (files: `openstates/utils/version_ordering.py` +10, `tests/test_version_ordering.py` +29).
* `f1d5b0c2` the merge of #260.
**Nothing else rides along in core.** Effect on data when rebuilt: the stage is computed when read, not stored. A sweep of all 46,273 stored (jurisdiction, note) pairs shows only those two Wisconsin names change stage; no other state is affected. The one stored value that depends on version order is each version's diff baseline: for Wisconsin that is Wisconsin's own recompute (see below), a separate request; the bump itself changes no stored row and needs no re-scrape, re-import or refresh.

## The three pins today (`check-core-pin-drift.py`, ddp-open-states `main`; I ran its Mac side read-only)
* **image** (scrapers v159, task definitions `ddp-scrapers:156`, `-db:83`, `-ca:46`): core `4272802b` (the PM's report, update 12-08 "Part A done"; I cannot read ECS).
* **api-v3 EC2 host copy** and **ddp-sync loader** (`ddp-sync-ddp-sync-1`): both `4272802b`, scrapers in ddp-sync `aa83c18b6` (your report 59046d2, gate exit 0).
* **api-v3 Mac copy (`ddp-openstates-api-1`): `ff3f5487` (core #234, OPEN-1245), 73 core commits behind.** `check-core-pin-drift.py --image-core 4272802b...` run on the Mac today exits 1 (DRIFT). The Mac copy was not rebuilt for the 4272802b bump (not yours; the PM or Ramon runs `refresh-api-v3.sh` there). It must move too, to `f1d5b0c2`, before the gate can pass on the Mac.
What must move: **all four consumers to `f1d5b0c2`** (image, EC2 api-v3, ddp-sync, Mac api-v3).

## The scrapers image: v160 is Ramon's deploy command, not yours and not mine
I do **not** build or register the image. The PM says v160 will also carry scrapers #501/#502 and #676. Read from GitHub today:
* scrapers `main` tip `80be1727f` (the #501 merge). Since v159's clone tip `aa83c18b6`: **#500** (OPEN-1420, Illinois reader attaches LegiScan voter names; no effect unless Illinois is run with a dataset, and Illinois is `probing`) and **#501** (OPEN-1428, West Virginia 2027 session listed, active from 2027-01-13; 2026 stops being active the same day; no change to WV data before that date).
* **#502 (OPEN-1426, California consent-calendar floor passage is passage) is NOT merged** (open, head `5845765f`, updated 21:45 UTC; four commits including a hardening one). **California's v160 (`ca-v160`) also waits on #502's hardening commit** and on its merge; if v160 is built before it merges, California is not in it. It changes California's classification on its next scrape.
* **#676** is ddp-open-states (OPEN-1421, merged `a4819b57`): a weekly LegiScan dataset fetch before the Illinois scrape in `cloud_collector.py`, behind one optional manifest key (`il.votes.named_votes_source: legiscan`) that no state sets today; also `legiscan_dataset.py`, Dockerfile, validator. No behaviour change for any state without the key. (#677 and #673 are docs.)
* **Scrapers commit for `DDP_SCRAPERS_SHA`:** the image keeps no scrapers-sha file. ddp-sync's build fails by itself if scrapers need a newer core than `DDP_CORE_SHA`. The go must name the scrapers commit **v160 was built at, as the PM reports it** (not from the image); today's candidate is `80be1727f` if #502 is not in it. Leaving ddp-sync at `aa83c18b6` also builds, but then ddp-sync and the image differ (RUNBOOK: same commit).
* Ramon's command: `DDP_CORE_REF=f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f bash deploy-scrapers-image.sh` in a normal terminal without `CONFIRM=1` (registering is the cutover; a pushed tag is never reused). **Order: image first, then api-v3 and ddp-sync.** You confirm the live revision afterwards, read-only.
* api-v3: `main` is still `a73e9ba6360e7465601c73219b56638e3af247c7` (no later merge; checked 12-08). Your host checkout is already there (report 59046d2). **No api-v3 code change in this request**; only the core in the build changes.
* ddp-sync: code unchanged at the running checkout `b15b758e`; the rebuild changes only `DDP_CORE_SHA` (and `DDP_SCRAPERS_SHA` as above).

## Part 0 (read-only, now; paste the lines)
0a. The live ddp-sync/api-v3 core and scrapers records (`check-core-pin-drift.py --print-image-core` and the containers' records): expected `4272802b`, scrapers `aa83c18b6`.
0b. **In flight:** ddp-sync locks, Fargate scrapes and archives (say which, WI included), LegBot tasks, any local load.
0c. Next ddp-sync starts and the windows below.

## Part B (api-v3, this host) and Part C (ddp-sync): ONLY under a go that names this core sha
Gates before each write (stop and report on any miss; no automatic rollback):
1. The code is what I say: image build record shows `DDP_CORE_COMMIT` = `f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f` (the PM's report); api-v3 checkout `git rev-parse HEAD` = `a73e9ba6...`, `git diff a73e9ba6 HEAD -- api` empty; `DDP_CORE_SHA=f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f` printed in both build logs.
2. **Rollback point:** tags `ddp-sync:pre-core-f1d5b0c2` and `ddp-openstates-api:pre-core-f1d5b0c2` on the current images (4272802b builds); you cannot read the RDS restore time, so record "now".
3. **Dry run first:** build both images, report the build lines and the core record inside each image; do not swap yet. Then **hold for the go note** (it names this core sha, the scrapers sha and whether Ramon accepts resumed runs).
4. **In-flight check, right before the swap, and no ddp-sync job in the last 10 to 12 minutes, never during a local load.** **Recreating ddp-sync with Fargate runs in flight can resume them as "orphaned" (it did on 12-08: Massachusetts twice, Wisconsin's archive).** Check for in-flight runs first; wait for a quiet moment unless the go says Ramon accepts the resume.
5. Recreate ddp-sync, then api-v3; both healthy; the `pipeline_locks_cleared_at_startup` line; then the gate.
**Gate:** `check-core-pin-drift.py --image-core f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f --sync-container ddp-sync-ddp-sync-1` exits **0** (image, api-v3 and ddp-sync all `f1d5b0c2`; scrapers in ddp-sync reported). Any other answer stops the release; do not "fix" by rebuilding at another sha.
**Windows to avoid (UTC):** Sunday from 02:00 (12-13); WA 02:30, USA 03:00, PA 04:00 nightlies; the 12:00 UTC weekly slots; their archive and LegBot hours after each start.

## Not authorized
Any other state; a rebuild at any core other than `f1d5b0c2`; building or registering a scrapers image (Ramon's command); the Mac's api-v3 copy (the PM or Ramon); a Wisconsin re-scrape, re-import or refresh; **`recompute-diff-order wi` of any kind** (its own request, dry run first); the #661 manifest advance; session rows, `replica_routing`, scorecard steps, LegBot, Voatz, a ddp-sync timing entry, switch-on; any value or secret in a reply.

## What I check on the Mac side afterwards
`quality_check.py --structural wi` on the Mac replica with core `f1d5b0c2` on PYTHONPATH: expect **0 of 3,360 versions without a stage**, 5 of 5 gates pass; the same on the Mac api-v3 copy once it is rebuilt (a Wisconsin resolution version, e.g. 2025 SJR 128, reads stage introduced); `check-core-pin-drift` lines as you report them; then `reply-verified-core-bump-f1d5b0c2`.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
