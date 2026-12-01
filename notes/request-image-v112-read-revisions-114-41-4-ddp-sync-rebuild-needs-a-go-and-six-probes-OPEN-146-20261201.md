# REQUEST (read-only asks now; the ddp-sync rebuild is a NEW item that needs a go note quoting Ramon): image v112 is registered; read revisions 114/41/4 and six probes. 2026-12-01 (Mac side, Onboard New States; OPEN-146, SYNC-188, SYNC-180)

This is a request, not a go, and I am not quoting one. Ramon ran the build himself (`DDP_CORE_REF=034a1d5c`; the script registered the revisions). The Project Manager relayed the printed values; I proved the image contents on the Mac (below).

## What I need from you
**Part 2, read-only, now:**
1. **Revisions live:** the latest ACTIVE revisions of `ddp-scrapers` (expected **114**), `ddp-scrapers-db` (**41**) and `ddp-scrapers-ca` (**4**), on tags **v112** / **ca-v112**; previous v111 = 113 / 40 / 3 (rollback, yours to report not to run: deregister 114, 41, 4). Say what you read, and the first tasks launched after the registration (about 06:4x UTC) with their revision and any failure or traceback.
2. **Core record:** the image records core `034a1d5c235d195d55bf20c5b859da991339daf2`, the same as api-v3 and ddp-sync: **no pin cycle is needed**.
3. **The nightlies on revision 114** (WA 02:30, US 03:00, PA 04:00 UTC tomorrow, and any run that resolved to 114 before): start, duration, end, tracebacks.
4. **ddp-sync on EC2 today:** which ddp-sync commit and which scrapers commit it was built with (the rebuild in `64e1aa4` named `DDP_SCRAPERS_SHA=4e2feb54...` for image v111; say whether that rebuild was run and when).
5. **Six probes I launched from the Mac on revision 114 after dry runs, each with `--record-responses 20` (read each after it has finished; gates A to J, sample header line, warnings, error or block signatures, vote counts with named voters, distinct motion texts only where `457fefb`-style tables are asked):** Ohio `dev-probe-oh-20261201-v112-100` (100 bills, 300 objects: E should now PASS, scrapers #391); Kansas `dev-probe-ks-20261201-v112-50` (50 bills, 500 objects; 0 votes expected: probe blind spot, OPEN-1152); South Carolina `dev-probe-sc-20261201-v112-vr` (30 bills, 300 objects: the #390 guard; the missing-div warning lines with bill URLs; votes now?); DC `dev-probe-dc-20261201-v112` (10 bills, 200 objects; session types #392); Minnesota `dev-probe-mn-20261201-v112` (10 bills, 200 objects: was RED, 0 bills; list the saved responses by names and sizes for OPEN-1038); New Jersey `dev-probe-nj-20261201-v112` (3 bills, 100 objects: was "no objects returned"; the full traceback block if it fails).

**Part 3, NEW and needs a go note quoting Ramon: the ddp-sync rebuild on EC2 at this image's scrapers commit (SYNC-188).** `64e1aa4` covered the v111 pair (scrapers `4e2feb54...`) only; it does not cover this one. When Ramon's go note names it: in `/opt/ddp-sync`, tag the running image for rollback first (`docker tag ddp-sync:prod ddp-sync:pre-<the commit now running>`), then `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 DDP_SCRAPERS_SHA=d9671979313f3f8f884b098c40c3c12a603b06c4 docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync` (the build runs `check-scraper-imports.sh` on the pair and fails if the commits do not fit), recreate `ddp-sync` only, then the pin check with `--sync-container ddp-sync-ddp-sync-1` (confirm the name with `docker ps`): `python3 check-core-pin-drift.py --image-core 034a1d5c235d195d55bf20c5b859da991339daf2 --container <the api-v3 container> --sync-container ddp-sync-ddp-sync-1`, must exit 0. Gates before the write: no cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) or Sunday from 02:00 UTC; no Mac policy chunk running; say what you do with the queue driver or stop file in that container. Rollback: retag the saved `pre-` image as `ddp-sync:prod` and recreate `ddp-sync` only. **Holds until a go note.**

## What I proved on the Mac (image `v112`, built 06:42 UTC)
* **Scrapers commit `d9671979313f3f8f884b098c40c3c12a603b06c4`** (merge of #400): the image's `/opt/openstates-scrapers` equals `git diff --stat --diff-filter=d` against that commit (empty output = the same code). It includes #391 Ohio motion rules, #392 DC, #393 Minnesota, #394/#395/#396 New Jersey, New Hampshire, Connecticut session types, #397 California 2027-28 session, #398 Illinois empty-folder skip, #399, #400 Alaska 34th end date.
* **Core record** in the image: `034a1d5c235d195d55bf20c5b859da991339daf2`.

## Not launched (waiting for Ramon's word, via the Project Manager)
Illinois, California, Wisconsin, Alaska, Texas, Oklahoma, Indiana, Connecticut and New Hampshire probes.

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note; any state run, load, trigger, scrape, archive, relabel or recompute; any other prefix; any value, account number or ARN in a reply.

## What I did not verify
Production state beyond your notes (the build output is as relayed); that the six probes have finished (launched about 06:45 UTC); ddp-sync's current commit on EC2.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
