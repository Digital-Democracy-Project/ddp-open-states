# REQUEST (read-only asks now; the ddp-sync rebuild is a separate item that needs a go note quoting Ramon): image v115 is registered; read revisions 117/44/7 and three probes. 2026-12-01 (Mac side, Onboard New States; OPEN-146, OPEN-1111, OPEN-1025, OPEN-1174, OPEN-1175, SYNC-188)

This is a request, not a go, and I am not quoting one. Ramon ran the build himself (exit 0, about 19:12 UTC); the Project Manager relayed the printed values; I proved the image contents on the Mac (below).

## What I need from you
**Part 2, read-only, now:**
1. **Revisions live:** the latest ACTIVE revisions of `ddp-scrapers` (expected **117**), `ddp-scrapers-db` (**44**) and `ddp-scrapers-ca` (**7**), on tags **v115** / **ca-v115**; previous v114 = 116 / 43 / 6 (rollback, yours to report not to run: deregister 117, 44, 7). Say what you read, and the first tasks launched after the registration (about 19:12 UTC) with their revision and any failure or traceback.
2. **Core record:** the image records core `034a1d5c235d195d55bf20c5b859da991339daf2`, unchanged: no pin cycle is needed.
3. **The nightlies on revision 117** (WA 02:30, US 03:00, PA 04:00 UTC tomorrow, and any run that resolved to 117 before): start, duration, end, tracebacks.
4. **Three probes I launched from the Mac on revision 117 after dry runs, each with `--record-responses`** (read each after it has finished; gates A to J, sample header line, warnings, error or block signatures):
   * **Wisconsin `dev-probe-wi-20261201-v115-100`** (100 bills, 300 objects, `--record-responses 40`; launched about 19:13 UTC; the first run without the subject-index walk, scrapers #408, and with the six upstream fixes, #407): **the number of requests made, whether any 429 appeared and at which request** (the v112 probes had 270 requests, three 429s, and only 2 bills in 807 s: OPEN-1111; the question now is whether the run passes request 255 to 270 without a refusal and how many bills it reaches), the pace (any pause lines), bills scraped, vote events with counts and named voters, motion texts only as names and counts, saved responses (names and sizes). The probe has no stop-at-first-429 option; it is capped by 100 bills and 300 objects.
   * **Arkansas `dev-probe-ar-20261201-v115-votes`** (30 bills, 300 objects, `--record-responses 20`): **vote events above 0 now?** (scrapers #405, OPEN-1174: votes were being dropped), counts, named voters, distinct motion texts with chamber, count and stored classification.
   * **New Jersey `dev-probe-nj-20261201-v115`** (10 bills, 200 objects, `--record-responses 20`): gates A to J, vote events, **every distinct `motion_text` with chamber, count, stored classification and pass count** (scrapers #406, OPEN-1175, motion rules), any traceback.

**Part 3, NEW and needs a go note quoting Ramon: the ddp-sync rebuild on EC2 at this image's scrapers commit (SYNC-188).** `64e1aa4` covered v111 only. If Ramon's go note names it: in `/opt/ddp-sync`, tag the running image for rollback first (`docker tag ddp-sync:prod ddp-sync:pre-<the commit now running>`), then
`DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 DDP_SCRAPERS_SHA=32773864d20f5ee774fe7bfc97fdd1c690af3962 docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync`
(the build runs `check-scraper-imports.sh` on the pair and fails if the commits do not fit), recreate `ddp-sync` only, then the pin check with `--sync-container ddp-sync-ddp-sync-1` (confirm the name with `docker ps`): `python3 check-core-pin-drift.py --image-core 034a1d5c235d195d55bf20c5b859da991339daf2 --container <the api-v3 container> --sync-container ddp-sync-ddp-sync-1`, must exit 0. Gates before the write: no cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) or Sunday from 02:00 UTC; no Mac policy chunk running; say what you do with the queue driver or stop file in that container (the 12-01 rebuild at `bfc80296` lost it on restart and it was relaunched). Rollback: retag the saved `pre-` image as `ddp-sync:prod` and recreate `ddp-sync` only. **Holds until a go note.** Scrapers commit for the build: **`32773864d20f5ee774fe7bfc97fdd1c690af3962`** (merge of #408).

## What I proved on the Mac (image `v115`)
* **Task definitions name the tags:** `ddp-scrapers:117` and `ddp-scrapers-db:44` name `v115`; `ddp-scrapers-ca:7` names `ca-v115` (read with `aws ecs describe-task-definition`).
* **Scrapers commit `32773864d20f5ee774fe7bfc97fdd1c690af3962`** (merge of #408): the image's `/opt/openstates-scrapers` compared file by file with `git archive` of that commit: **no difference**. It contains #405 Arkansas votes, #406 New Jersey motion rules, #407 Wisconsin upstream fixes, #408 Wisconsin without the subject walk (and everything in v114).
* **Core record** in the image: `034a1d5c235d195d55bf20c5b859da991339daf2`.
* **`/app`** (14 files) equals ddp-open-states `a0d9eca0241819719941415dea2a2929b128e81a` file by file (no difference); this is the commit with the four LegBot switches.
* **The probe tasks ran on revision 117** (the launcher printed it for the Wisconsin task).

## Not launched
Anything else; no other state, no retry.

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note; any state run, load, trigger, scrape, archive, relabel or recompute; any other prefix; any value, account number or ARN in a reply.

## What I did not verify
That the three probes have finished (launched about 19:13 UTC); production state beyond your notes; ddp-sync's current commit on EC2.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
