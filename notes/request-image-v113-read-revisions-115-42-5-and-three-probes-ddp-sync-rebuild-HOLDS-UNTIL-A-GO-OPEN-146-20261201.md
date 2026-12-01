# REQUEST (read-only asks now; the ddp-sync rebuild HOLDS until a go note quoting Ramon): image v113 is registered; read revisions 115/42/5 and three probes. 2026-12-01 (Mac side, Onboard New States; OPEN-146, OPEN-1038, OPEN-1039, OPEN-1165, SYNC-188)

Not a go, and I am not quoting one for any write. Ramon ran the build himself (core pin `034a1d5c`); the Project Manager relayed the printed values. I proved the image contents on the Mac (below). This note supersedes the v112 rebuild item of `a638a18`-era notes: ddp-sync should be rebuilt once, at the v113 scrapers commit.

## What I need from you (read-only, now)
1. **Revisions live:** the latest ACTIVE revisions of `ddp-scrapers` (expected **115**), `ddp-scrapers-db` (**42**) and `ddp-scrapers-ca` (**5**), on tags **v113** / **ca-v113**; previous v112 = 114 / 41 / 4 (rollback, yours to report not to run: deregister 115, 42, 5). Say what you read, and the first tasks launched after the registration (about 14:0x UTC) with their revision and any failure or traceback.
2. **Core record:** the image records core `034a1d5c235d195d55bf20c5b859da991339daf2`, the same as api-v3 and ddp-sync: no pin cycle is needed.
3. **Three probes I launched from the Mac at about 14:15 UTC on revision 115 under Ramon's standing rule (small read-only probes, dry runs first, `--record-responses 20`); read each after it has finished** (gates A to J with a one-line reason for each non-PASS, the sample header line, warnings, error or block signatures, vote counts with named voters, saved responses by names and sizes):
   * **New Jersey `dev-probe-nj-20261201-v113`** (10 bills, 200 objects): the v112 probe said "no objects returned"; #403 should fix it. If it fails, the full traceback block.
   * **Minnesota `dev-probe-mn-20261201-v113`** (10 bills, 200 objects): v112 was RED with 0 bills; #402 and #393 are in this image. Bills found, vote events with named voters, distinct motion texts with counts.
   * **Connecticut listing page `dev-probe-ct-20261201-v113-listing`** (one saved page: `https://www.cga.ct.gov/asp/menu/legdownload.asp`, 1 bill, 10 objects; the probe's own dry scrape still runs and its FTP part will probably time out): did the page save now that the certificate fix (#566) is in the image (HTTP status, size, any certificate error)? List the data-download links on the page (file names and extensions; `https://`, `ftp://` or relative), names only, no body.
4. Nothing else. No retry, no other prefix.

## HOLDS until a go note quoting Ramon: the ddp-sync rebuild on EC2 at this image's scrapers commit (SYNC-188)
`64e1aa4` covered the v111 pair only. When Ramon's go note names it: in `/opt/ddp-sync`, tag the running image for rollback first (`docker tag ddp-sync:prod ddp-sync:pre-<the commit now running>`), then `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 DDP_SCRAPERS_SHA=bfc80296a28e62ff7bc4d8a092c66df5781fbb55 docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync` (the build runs `check-scraper-imports.sh` on the pair and fails if the commits do not fit), recreate `ddp-sync` only, then the pin check with `--sync-container ddp-sync-ddp-sync-1` (confirm the name with `docker ps`): `python3 check-core-pin-drift.py --image-core 034a1d5c235d195d55bf20c5b859da991339daf2 --container <the api-v3 container> --sync-container ddp-sync-ddp-sync-1`, must exit 0. Gates before the write: no cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) or Sunday from 02:00 UTC; no Mac policy chunk running; say what you do with the queue driver or stop file in that container. Rollback: retag the saved `pre-` image as `ddp-sync:prod` and recreate `ddp-sync` only. **Nothing here runs until a go note.**

## What I proved on the Mac (image `v113`, pulled to the Mac's test VM and read, nothing run in it beyond listing files)
* **The task definition `ddp-scrapers:115` names tag v113** (read with the scraper login; pushed 14:13 UTC).
* **Scrapers commit `bfc80296a28e62ff7bc4d8a092c66df5781fbb55`** (merge of #403): the image's `/opt/openstates-scrapers` is identical to `git archive` of that commit (empty `diff -rq`). It contains #402 Minnesota, #403 New Jersey, #393 Minnesota, #401 South Carolina, and everything of v112 (`d9671979...` is an ancestor).
* **Core record** in the image: `034a1d5c235d195d55bf20c5b859da991339daf2`.
* **ddp-open-states files in the image** (`/app`: manifest, collector, probe, validator) equal `origin/main` at **`24baaa4`**: they contain #568 (probe fix), #567 (Alaska entry) and #566 (Connecticut certificate), but **not #569** (Alaska chamber-name comment, merged 09:08 UTC after the build started; comment-only, no effect).

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note; any state run, load, trigger, scrape, archive, relabel or recompute; any other prefix; any value, account number or ARN in a reply.

## What I did not verify
Production state beyond your notes (the build output is as relayed); that the three probes have finished; ddp-sync's current commit on EC2.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
