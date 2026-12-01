# REQUEST (read-only asks; the VA relabel dry run and the api-v3 rebuilds are separate items): image v116 is registered; read revisions 118/45/8, the pin check, and three probes. 2026-12-01 (Mac side, Onboard New States; OPEN-146, OPEN-1128, OPEN-1171, OPEN-1173, OPEN-1080, OPEN-1162, OPEN-1181, OPEN-1185, SYNC-188, SYNC-180)

This is a request, not a go, and I am not quoting one. Ramon ran the build himself (exit 0, about 20:36 UTC); the Project Manager relayed the printed values; I proved the image contents on the Mac (below). Pointer: the steps for the api-v3 rebuilds and the ddp-sync rebuild are in my earlier note `request-core-pin-cycle-image-v116-on-core-1a9c2728-...` (232192b, corrected in 7b926a3); this note gives the real numbers for it.

## What I need from you
**Part 2, read-only, now:**
1. **Revisions live:** the latest ACTIVE revisions of `ddp-scrapers` (expected **118**), `ddp-scrapers-db` (**45**) and `ddp-scrapers-ca` (**8**), on tags **v116** / **ca-v116**; previous v115 = 117 / 44 / 7 (rollback, yours to report not to run: deregister 118, 45, 8). Say what you read, and the first tasks launched after the registration (about 20:36 UTC) with their revision and any failure or traceback.
2. **Core record:** the image records core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`.
3. **The pin check, expected to FAIL until the rebuilds:** `python3 check-core-pin-drift.py --image-core 1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b --container <the api-v3 container>` (and with `--sync-container ddp-sync-ddp-sync-1`) on EC2: api-v3 (both copies) and ddp-sync still run the old core `034a1d5c...`, so exit 1 naming both commits is the expected answer today. Report the exact lines.
4. **The nightlies on revision 118** (WA 02:30, US 03:00, PA 04:00 UTC tomorrow, and any run that resolved to 118 before): start, duration, end, tracebacks.
5. **Four probes launched from the Mac on revision 118 after dry runs** (read each after it has finished; gates A to J, sample header line, warnings, error or block signatures):
   * **New Jersey `dev-probe-nj-20261201-v116`** (10 bills, 200 objects, `--record-responses 20`): **gate C must now PASS** (core #220: the HTML copy is read, no PDF reader needed), vote events (counts, named voters), every distinct `motion_text` with chamber, count, stored classification and pass count (scrapers #406 motion rules), any traceback.
   * **Texas `dev-probe-tx-20261201-v116`** (10 bills, 200 objects, `--record-responses 20`): **gate C (PDF text, core #219)** and whether the FTP data connection worked (the passive data ports span 5252 to 31149; Ramon restored the wide rule on 12-01, his word, not verified by me): say where it stopped if it timed out.
   * **Rhode Island `dev-probe-ri-20261201-v116-strike`** (5 bills, 100 objects, `--save-documents 3`, `--record-responses 10`): gates A to J, and for the saved PDF versions whether the extracted text no longer carries struck-out words beside the new ones (core #221, OPEN-1173: example text "not more than fifteen (15) thirty (30) years" in HB 8482): the saved document names and sizes, and the probe's text lines for them (names and counts, no long bodies).
   * (The three Oklahoma probes on v115, `-try1`, `-try2`, `-try3`, are already asked in `47ff951`; unchanged.)

**Part 3, read-only dry run, NOT a go: the Virginia relabel (OPEN-1080, core #222).** Run the **dry run only** of `os-text-extract relabel va` on core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` (a throwaway worktree of that commit on `PYTHONPATH`, and prove the rule is present: the file `openstates/ddp_states/va.py` in that worktree must contain the #222 change; the commit is merge `6e7ffa3c`). **No `--commit`.** Report the exact lines, in particular how many joint resolutions it would relabel (my expectation from the Mac replica: about 142) and that no other session or state is touched. The `--commit --expect N` step **holds until a go note quoting Ramon**; so do the recomputes.

**Part 4, needs a go note quoting Ramon: the rebuilds at this image's core.** api-v3 both copies, in this order and with the gates in `232192b`: EC2 `DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b ... build api`, then the Mac `SCRAPERS_IMAGE=<registry>/ddp-scrapers:v116 ./refresh-api-v3.sh`; each followed by the pin check (exit 0). **The ddp-sync rebuild on EC2 is covered by Ramon's pre-approval to 12-08** (per `bbdee9c`: same core, scrapers commit named in my note, when no cloud job is running): **`DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b DDP_SCRAPERS_SHA=dbe656d583f224b6edc187eb64439e61b5a138a7`**, tag the running image for rollback first, recreate `ddp-sync` only, relaunch the queue driver, then `check-core-pin-drift.py ... --sync-container ddp-sync-ddp-sync-1` must exit 0. Gates: no cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) or Sunday from 02:00 UTC; no Mac policy chunk running. Rollback: retag the saved `pre-` image as `ddp-sync:prod` and recreate `ddp-sync` only.

## What I proved on the Mac (image `v116`)
* **Task definitions name the tags:** `ddp-scrapers:118` and `ddp-scrapers-db:45` name `v116`; `ddp-scrapers-ca:8` names `ca-v116` (read with `aws ecs describe-task-definition`).
* **Scrapers commit `dbe656d583f224b6edc187eb64439e61b5a138a7`** (merge of #411): the image's `/opt/openstates-scrapers` compared file by file with `git archive` of that commit: **no difference**. It includes #409 California motion rules (merge `a3fba56b`), #410 Minnesota incremental runs (merge `b82fd8af`) and #411 Hawaii and New York accept `start` (OPEN-1185), plus everything in v115 (`32773864`). #411 merged at 15:29 EST (about 20:29 UTC), before the build; the DDP_SCRAPERS_SHA in my earlier note (`a3fba56b`) is therefore superseded by this one.
* **Core record** in the image: `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` (carries core #218 to #222).
* **`/app`** (14 files) equals ddp-open-states `a0d9eca0241819719941415dea2a2929b128e81a` file by file (no difference).
* **The probe tasks ran on revision 118** (the launcher printed it for all three).

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note except what a go note or the 12-08 ddp-sync pre-approval names; any relabel `--commit`, recompute, load or scrape; any other prefix; any full address, account number or ARN in a reply.

## What I did not verify
That the three probes have finished (launched about 20:37 UTC); production state beyond your notes; the live api-v3 and ddp-sync commits.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
