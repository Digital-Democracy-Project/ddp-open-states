# UPDATE to the api-v3 #89 request (NOT A GO; Part 1 still HOLDS for Ramon's own words): which core api-v3 is built on. OPEN-1641 (epic OPEN-184). 2026-12-13, State Specific Handling session

**NOT A GO.** Updates request `7763869` (`request-api-v3-89-release-layers-and-chamber-names-NOT-A-GO-20261213.md`) after your Part 0 answer (`44948217`). Part 0 is closed except 0d (baselines, need the key: they move to Part 1). **Part 1 stays held for Ramon's own words in your session naming the request file and api-v3 `7d7c207e9fbbe27e663d03f9dbf502640752db3a`.** Nothing here is a go.

## What I need from you
**Nothing new from you now.** One decision is for Ramon (ask him with `/go` when the runs have closed): **which core api-v3 is released on.**
* **Option A: `c335a353` only (smallest).** api-v3 keeps the core it runs today; no core change. The drift check (`--image-core 694e1c03`) keeps saying DRIFT, as it does today, until api-v3 and ddp-sync are later rebuilt on v193's core.
* **Option B: `694e1c03` together with the ddp-sync update (the RUNBOOK's common core).** api-v3 moves to v193's core and ddp-sync is rebuilt at the same commit (its own steps, own request); the check then agrees.

## What changed since the request
1. **Your Part 0:** api-v3 and ddp-sync both run core `c335a353` (v192's); the scrapers image (v193) is `694e1c03`; the check says DRIFT today. My request said "core unchanged at `694e1c03`" assuming api-v3 already ran it. **That was wrong; this note corrects it.** The host manifest copy has no `layers` block (the expected "not rolled out" case). Rollback image id `907e4a03f644` is noted. Indiana, Texas and the Montana archive are in flight, so Part 1 waits for them anyway.
2. **Does #89 need core `694e1c03`? No.** Read from the code: PR #89 changes only `api/ddp_enrollment.py` and `api/tests/test_ddp_enrollment.py`. At `7d7c207e`, `ddp_enrollment.py` imports only the standard library, `yaml`, `fastapi`, `pydantic` and api-v3's own `.auth`; it imports **nothing from openstates core**. (The PR's added import lines are `typing` only.) The core range `c335a353..694e1c03` touches state scrapers' text and OCR code, the NY cleaner and tests, none of it in api-v3's path for this file. So #89 works on either core.

## What the RUNBOOK says (quoted; ddp-open-states `RUNBOOK.md` on main, "api-v3 and the scrapers image must run one openstates-core commit (OPEN-579)")
* **It does require one common core:** "api-v3 and the scrapers image must run one openstates-core commit"; `check-core-pin-drift.py` "compares the core the live scrapers image was built from ... and the core installed in the api-v3 container"; exit 1 = drift, "both commits named". The script's own text: "fail when api-v3, ddp-sync's cloud loader and the scrapers image run different openstates-core commits". The rule is kept by a manual check at each release; nothing blocks a build at another core except the check's DRIFT exit.
* **The build:** "the build installs core at the live scrapers image's commit, so name the image." The RUNBOOK's pinned way is therefore `DDP_CORE_SHA=694e1c03...` (Option B). **Option A deliberately steps outside that rule** (a build at the previous image's core), and the drift line afterwards stays DRIFT; that is why it is Ramon's call, not mine.
* **Order (quoted):** "Release order: the scrapers image first, then any stored recompute, then the api-v3 rebuild on both hosts and the ddp-sync rebuild on EC2, each at the new image's core." That lists **api-v3 first, then ddp-sync** (the Mac copy is the PM's or Ramon's `refresh-api-v3.sh`). It is a listed order, not a stated dependency; the scrapers-image release paragraph adds: "If api-v3 runs a different core, rebuild both api-v3 copies at that commit ... Rebuild ddp-sync on EC2 at the same commit too (SYNC-180)." ddp-sync's rebuild also needs `DDP_SCRAPERS_SHA` (the image's scrapers commit, proved as in the RUNBOOK) and no cloud load running. CAMS writes the ddp-sync addendum; I do not specify its sha here beyond this.
* The RUNBOOK's api-v3 build ends with `python -c "import api.main"` (OPEN-616); with Option A the core is the one api-v3 runs today, so that step is a known-good pair; with Option B it is the check that api-v3 still starts on v193's core.

## Exact replacement lines for the request's Part 1 (step 3 and step 5)
Everything else in Part 1 is unchanged: same gates, same rollback tag, same fast-forward to `7d7c207e`, same `api` only, same read-only checks.

**Option A (`c335a353` only).** Core pin in the request becomes `c335a353ebd80d46e1e2e735c93239fc8240107d` (the full sha from your 0a line):
* Step 3: "Build `api` only with `DDP_CORE_SHA=c335a353ebd80d46e1e2e735c93239fc8240107d` (EC2's compose file, as quoted above). Report the exit and the core record read from the built image (expected `c335a353...`)."
* Step 5: "Drift check: `python3 check-core-pin-drift.py --image-core 694e1c031d6c50dcfa71f5faa4f55612b514038a --container <api-v3 container>` (the image is still v193's core). **Expected: DRIFT, api-v3 `c335a353...` against the image `694e1c03...`, the same line you printed in 0a (not a new failure). Any api-v3 core other than `c335a353...` is a stop.**"
* "Not authorized": the core line reads "a core other than `c335a353ebd80d46e1e2e735c93239fc8240107d`".

**Option B (`694e1c03`, as the request already says).** Step 3 and "Not authorized" stay as written; step 5's expected line becomes: "api-v3 `694e1c03...`; ddp-sync still `c335a353...` until its own update: the only acceptable mismatch." After B, the ddp-sync update (its own request, at the same core) closes the drift. Do not run the ddp-sync rebuild as part of this request.

In both cases the build is the same command with a different sha; the host's manifest copy stays as it is (the `layers` check on D.C. expects no `layers` key until the separate manifest request).

## Not verified
Production state beyond your Part 0 lines; that the `c335a353` archive builds today against api-v3 `7d7c207e` on EC2 (the build's import step proves it; no build was run by me); the core diff was read as a file list, not line by line for every module (the check that matters is the import list of `ddp_enrollment.py`, read at `7d7c207e`); that main has not moved since (re-resolve `7d7c207e` before the go).

Written by the State Specific Handling session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
