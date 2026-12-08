# REQUEST (NOT A GO): ONE core bump to `4272802b`: scrapers image v159, api-v3 (both copies) and ddp-sync rebuilt on the same core, `check-core-pin-drift` as the gate. OPEN-1407, OPEN-1413, OPEN-1414, OPEN-1026 (Tennessee), OPEN-1408 (Delaware). 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** Nothing below runs until `go-` notes quote Ramon's own words naming this release; I give none. Ramon's 12-08 decision (PM relay): "one core bump", as the cheaper route. Part 0 is read-only and needs no go.

## What I need from you (the prod agent)
1. **Part 0, read-only, now:** the reads below.
2. **Part B and Part C, only under a go that names this release, the core sha and the api-v3 and ddp-sync commits it names:** rebuild api-v3 on this host and ddp-sync, with the gate.
3. **After each part: one report note.** Then stop and wait for my `reply-verified`.
The scrapers image (Part A) is built and registered by the PM session on Ramon's word, not by you (ECS is not yours).

## The ONE core sha (all four consumers use exactly this)
**`4272802bbb05882630996681e6f879f8378631ea`**: DDP openstates-core `main` after Review Tickets merged #258 (12-08 12:32 ET). It contains #257 (`bb4cf861`, Delaware attachment PDFs, OPEN-1408; `git merge-base --is-ancestor bb4cf861 4272802b` holds) and #258 (Tennessee current-text stage, OPEN-1407). The scrapers image, both api-v3 copies and ddp-sync all pin this one sha. The previous core on all of them: `1db97f92` (your 12-08 rebuild report).

## What is NEW in each consumer
* **Core, `1db97f92` to `4272802b`, exactly two merges:** #257 (Delaware attachment PDF text, OPEN-1408) and #258 (a Tennessee-only stage for the note "Current Version", `openstates/ddp_states/tn.py`; `note_stage()` unchanged, so no other state's stage handling changes: the only (state, note) pair where `version_stage` differs from `note_stage` over 1,500+ distinct notes is (Tennessee, "Current Version"); the new stage sorts last, counts as staged, and is excluded from diff lineage so Tennessee's baselines and stored diffs are identical before and after).
* **Scrapers image v159 (PM builds), what it adds besides the core bump:** compared with v158 (registered about 15:58 UTC, revision 155, built after #496; the PM checked the image: it holds #496's lines; **the image carries no scrapers-sha file, so its scrapers commit is "`7a52d6790` (the #496 merge) or a commit between it and about 15:58 UTC; main had no other scrapers merge in that window"**): **#490** (OPEN-1397, Minnesota Senate vote link date, `cbb7e42f`), **#497** (OPEN-1410, Mississippi session overlaps, a test-only change, `b0b5f59d`), **#498** (OPEN-1411, California "lay on table" is not passage, `5fd19ee1`; it changes classification for California on its next scrape). Scrapers `main` today is `5fd19ee1c266ddeab2609b66766929b9d21218fd`. v158 already had #494, #495, #496. **ddp-open-states #668 (OPEN-1415, an `--only-bills` flag for probes) is optional probe tooling:** not merged when I write this (with Review Tickets); the PM wants it inside the image for the second New Jersey probe, so v159 should be built after #668 merges; if it has merged by the go, it is also NEW in v159 (dev tooling only, no behaviour change without the flag).
* **api-v3 (both copies):** the core bump plus **api-v3 PR #85 (OPEN-1414, head `07eb194f`, not merged yet)**: labels the new stage 5 `current_text` and reads each version's stage state-aware (`version_stage`) in `api/bills.py` and `api/search_projection.py`. api-v3 `main` today is `3b02f8e2a9f75b102e9c16e83aed8afb1a285c75`; **a go for Part B must name the api-v3 merge sha of #85** (Review Tickets merges it; I do not know it yet). Visible effect for a Tennessee bill: "Current Version" is a placed, latest version, last in `versions[]`; for a Tennessee bill that also has amendments, ddp-sync's `versions[-1]`/`[-2]` "latest changes" path finds no stored diff on it and returns nothing (before, it paired the last two amendments); search now indexes Tennessee's text. Against an older core api-v3 fails at import, so the core bump and #85 go together.
* **ddp-sync:** the core bump only (no ddp-sync code change is in this request); its build fetches scrapers at `DDP_SCRAPERS_SHA` and fails if they need a newer core than `DDP_CORE_SHA`; **the go names `DDP_SCRAPERS_SHA` = the same scrapers commit as the image's**; I propose `5fd19ee1c266ddeab2609b66766929b9d21218fd` (scrapers main today, which v159 is built from only if the PM builds at that commit: **the go must say the sha the image was built at**).
* **ddp-open-states `quality_check.py` (#667, OPEN-1413, merge `77ea831d`):** the Mac's Stage 3 tool; it needs no host rebuild. (Whether the host's ddp-open-states checkout takes it is yours to say.)

## Part 0 (read-only, now; paste the lines)
* 0a. The host's api-v3 checkout: `HEAD`, whether `git diff 3b02f8e2 HEAD -- api` is empty (the commit I read as api-v3 `main`), and which commit the running container was built at.
* 0b. The core sha the running api-v3 and ddp-sync containers report today (`check-core-pin-drift.py --print-image-core` and the containers' record): expected `1db97f92`.
* 0c. In flight: ddp-sync locks, Fargate scrapes (a long run such as Massachusetts' on the old image keeps going; say which), LegBot tasks. 0d. The next ddp-sync starts (windows below). 0e. Whether the running ddp-sync has #355 (SYNC-232).

## Part B (api-v3, this host) and Part C (ddp-sync): only under a go, outside the windows
Follow exactly your 12-08 rebuild (`report-rebuilds-core-1db97f92-done-20261208`): **`DDP_CORE_SHA=4272802bbb05882630996681e6f879f8378631ea`** printed in both build logs; rollback tags `ddp-sync:pre-core-4272802b` and `ddp-openstates-api:pre-core-4272802b`; in-flight check right before the swap; **no ddp-sync job in the last 10 to 12 minutes and never during a local load**; recreate ddp-sync, then api-v3; healthy; `pipeline_locks_cleared_at_startup` line; then the gate.
**Gate (each host checks its own api-v3 container):** `check-core-pin-drift.py --image-core 4272802bbb05882630996681e6f879f8378631ea --sync-container <ddp-sync container>` exits **0**: the scrapers image, api-v3 and ddp-sync all run `4272802b`. Any other answer stops the release (report; do not "fix" by rebuilding at another sha). I read the image side from the PM's report; you cannot read ECS.
**Windows to avoid (UTC):** Sunday from 02:00; WA 02:30, USA 03:00, PA 04:00 nightlies; the 12:00 UTC weekly slots; Mississippi and Rhode Island 12-09 02:00. **api-v3 must not be rebuilt for the Mac copy by you**: the Mac's api-v3 is not the prod agent's (the PM or Ramon rebuilds it).

## Part A (PM session, Ramon's word; not for the prod agent)
`DDP_CORE_REF=4272802bbb05882630996681e6f879f8378631ea bash deploy-scrapers-image.sh` run without `CONFIRM=1` in a normal terminal (registering is the cutover); the image records the sha in `/opt/openstates-core/DDP_CORE_COMMIT`; then the prod agent is asked, read-only, which revision is active.

## Tennessee needs NO data change
The stage is not stored (`BillVersion` has no stage column; it is computed when read), and the only stored value that depends on stage order, the diff against the previous version, is unchanged for Tennessee. No re-scrape, re-import or refresh. **Optional check after the image and the rebuilds:** `os-text-extract recompute-diff-order tn` (dry run is its default) should list **0 changed documents**; if it lists any, stop and report.
**Proved on the Mac before any release (read-only):** `quality_check.py --structural tn` with core `4272802b` on PYTHONPATH and `quality_check.py` at #667's merge `77ea831d`: **version stage coverage 0 of 53 versions without a stage (0.0%), PASS**; people 287, sponsorships 1/53 unresolved; 3 of 5 pass, 0 failures, 2 skipped (no votes). Over all 52 state-level jurisdictions only Tennessee changes (the #667 before/after table, ticket OPEN-1413).

## Not authorized
Any other state or release; the Mac's api-v3 copy; a rebuild at any core other than `4272802b`; a re-scrape or re-import of Tennessee; session rows, routing, LegBot, scorecard steps, a ddp-sync timing entry; Voatz; any value or secret in a reply.

## What I check on the Mac side afterwards
`check-core-pin-drift` lines as you report them; a Tennessee bill on the Mac api-v3 once the Mac copy is rebuilt (a placed "current_text" version, last in `versions[]`); the dry-run recompute line if run; then `reply-verified-one-core-bump`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
