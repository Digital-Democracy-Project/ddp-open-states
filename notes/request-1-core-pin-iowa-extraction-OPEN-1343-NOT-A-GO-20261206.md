# REQUEST (NOT A GO): move production to openstates-core `6067154233a7adf76088cb1bfe4547783b12ba1d` (Iowa new-layout PDF text, OPEN-1343): scrapers image, then api-v3 and ddp-sync at the same core. 2026-12-06 (Mac side, Onboard New States; OPEN-1343, OPEN-673, OPEN-146)

Ramon was asked by pop-up on 2026-12-06 whether to send requests 1 and 2 and answered "Send both now (Recommended)" (relayed to me by the PM session). That is permission to post this request, **not a go for any production step**: I am not quoting a go, and the PM's relay is not Ramon's own go note. Nothing below is run until a go note in your session, said by Ramon himself, names **`DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d`**. Part 0 is read-only and can be answered now. This is step 1 of 3 for Iowa 2027: step 2 (`refresh-extraction ia` dry run for the 4 documents) and step 3 (the LegBot re-run) are separate request notes with their own gos.

## What I need from you (in this order)
1. **Part 0, read-only, now:** tell me which openstates-core commit each of the three places runs today: (a) the live scrapers image (revision of `ddp-scrapers`), (b) api-v3 on EC2, (c) ddp-sync on EC2. Paste the exact lines (the `DDP_CORE_COMMIT` records and `check-core-pin-drift.py` output).
2. **Part 1 (NOT yours; a human and the PM do it):** the new scrapers image is built at core `6067154233a7adf76088cb1bfe4547783b12ba1d` and registered by the PM. You do nothing here except read the PM's registration note when it appears (it must name the image tag, the three task-definition revisions, the core commit and the scrapers commit, each in full).
3. **Part 2, only under a go naming this note: api-v3 on EC2 rebuilt at core `6067154233a7adf76088cb1bfe4547783b12ba1d`**, recreate `api` only, run the pin check, report the exit code.
4. **Part 3, same go: ddp-sync on EC2 rebuilt at the same core** and at the scrapers commit the registration note names, recreate `ddp-sync` only, relaunch the queue driver, run the pin check, do a web check, report.
5. **Stop after your report.** Do not run the Iowa refresh (step 2) or LegBot (step 3) from this note.

## Not confirmed (read this first)
* How to make the throwaway worktree on the host: the RUNBOOK names the method, not the commands (matters for request 2; this pin does not use it).
* Whether the host's openstates-core checkout can fetch `6067154233a7adf76088cb1bfe4547783b12ba1d` (the Alaska reply of 12-06 showed a nested checkout missing a commit).
* The next image tag (`v147` is a guess), the three task-definition revisions and the scrapers 40-hex: the image does not exist yet; the PM's registration note must supply them.
* Whether the 12-06 rebuild of ddp-sync and api-v3 at `a2714461ffbd713fe34e1af6b2d59da9a339070f` (note `4c5d79b`) was ever done.

## Why (plain words)
* The 12-06 Iowa 2027 scrape (run `ia-e10591581443`, OPEN-673) loaded 4 pre-filed bills (1099XS, 1101XS, 1103XS, 1104SS). Their PDFs come from a new generator whose lines start with an invisible soft hyphen and carry no line numbers. Our Iowa reader found no numbered lines and stored **0 characters** for all four, so LegBot skipped all 4 as empty (`legbot-session-52b961e47c55`).
* **OPEN-1343 (openstates-core PR #247, merged as `6067154233a7adf76088cb1bfe4547783b12ba1d`, 12-06)** teaches the Iowa reader that layout (change commit `709d4b3ffc7d9c7867de076c9fb2317547065481`, which `6067154233a7adf76088cb1bfe4547783b12ba1d` contains: checked with `git merge-base --is-ancestor`). It reads the 4 papers as plain text, 1,935 to 6,217 characters by the PR's measurement. Only Iowa's reader changes; every older Iowa paper reads as before (the PR's tests).
* **Why a pin move at all:** the stored text is made at archive time by the core inside the scrapers image (Fargate archive task). Without a new image, the next Iowa scrape would store 0 characters again for any new-layout paper. The rule "the three core pins agree, exact 40-hex versions" (PLAN-push-button-onboarding, OPEN-146; RUNBOOK "api-v3 and the scrapers image must run one openstates-core commit", OPEN-579, SYNC-180) means api-v3 and ddp-sync follow the image.
* **What is NOT needed for this pin:** the one-off `refresh-extraction` of step 2 takes its core from a throwaway worktree on `PYTHONPATH` (RUNBOOK, "prod agent's one-off passes"), not from the image, so step 2 does not wait for Part 2 or 3. It only needs the commit to be fetchable into that worktree.
* **How big the change is:** core `ddp/main` is exactly `6067154233a7adf76088cb1bfe4547783b12ba1d`; the newest registered image (v146, ddp-scrapers:143, db:70, ca:33) is at core `a2714461ffbd713fe34e1af6b2d59da9a339070f`. Between those two the only commits are #247 and its change commit (`git log a2714461..ddp/main` read 12-06: two lines). The scrapers repo may have moved: the build clones scrapers `main` at build time and prints the commit; **use the printed one, not a guess**.

## Gates before each write (all must hold; report any that does not and stop)
* **G1** the go note names `6067154233a7adf76088cb1bfe4547783b12ba1d` in full 40 hex and is Ramon's own words (the PM's relay is not a go; the build refuses anything else).
* **G2 (Part 2 and 3)** the registered image's recorded core equals `6067154233a7adf76088cb1bfe4547783b12ba1d` (`--image-core`); if the PM's note names another core, stop and ask.
* **G3** no Iowa run in flight (a 409 on the trigger means stop), no ddp-sync job in the last 10 to 12 minutes. (No "cluster empty", "Sunday window" or "not while a scrape runs" gate: Ramon withdrew those; a restart does not orphan Fargate runs.)
* **G4** record "now" (UTC) as the restore point.
* **G5 (Part 3 only)** Part 2's pin check printed agree (exit 0) for api-v3 before ddp-sync is rebuilt.

## Part 0. Read-only baselines (production database; no write)
```sql
SELECT s.identifier, count(DISTINCT b.id) AS bills
FROM opencivicdata_legislativesession s
LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ia/government'
  AND s.identifier IN ('2025','2026','2026s1','2027')
GROUP BY s.identifier ORDER BY s.identifier;

SELECT b.identifier, d.id, d.version_note, length(d.raw_text) AS chars, d.is_error, d.is_bill_version,
       d.archive_location IS NOT NULL AS has_archive, d.updated_at
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ia/government' AND s.identifier = '2027'
ORDER BY b.identifier;
```
Mac replica read 12-06 to compare with: Iowa 2025 2,367 bills, 2026 1,920, 2026s1 7, 2027 4 (the replica counts can run slightly ahead of 12-05's 2,366 / 1,916). Second query: 1099XS (id 399632), 1101XS (399633), 1103XS (399635), 1104SS (399634): each `Prefiled`, 0 chars, `is_error` true, `is_bill_version` true, archive location present. **These must be unchanged after Parts 2 and 3** (a pin move rewrites no data).

Also read and paste: the `DDP_CORE_COMMIT` of the live image (`--image-core` from the PM's note), `python3 check-core-pin-drift.py --print-image-core`, the api-v3 container's core, `docker exec <ddp-sync container> cat /opt/openstates-core/DDP_CORE_COMMIT` and `/opt/openstates-scrapers/DDP_SCRAPERS_COMMIT`. If the 12-06 rebuild of both at `a2714461ffbd713fe34e1af6b2d59da9a339070f` (note `4c5d79b`) was never done, say so: the rebuild below then covers it, and the go note names only `6067154233a7adf76088cb1bfe4547783b12ba1d`.

## Part 1. The image (not yours)
A human builds it (Ramon's one command; an agent never runs it), as in the 12-01 pin-cycle note: `DDP_CORE_REF=6067154233a7adf76088cb1bfe4547783b12ba1d bash ~/Developer/repos/ddp-open-states/deploy-scrapers-image.sh` (the script refuses to push unless the image records exactly that sha). Expected tag `v147` / `ca-v147` (the script prints the real numbers; **NOT CONFIRMED** until it runs). The PM registers it and posts: tag, `ddp-scrapers`, `ddp-scrapers-db`, `ddp-scrapers-ca` revisions, core 40-hex, scrapers 40-hex. Rollback: deregister the three new revisions (previous = v146: 143 / 70 / 33).

## Part 2. api-v3 on EC2 at the new core (needs the go; you)
1. Tag the running image for rollback first: `ddp-openstates-api:pre-<the api-v3 commit now running>`.
2. `DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api` (a build without `DDP_CORE_SHA` fails; the last build step imports the app, so a build that finishes is an app that starts).
3. Recreate `api` only. Then `python3 check-core-pin-drift.py --image-core 6067154233a7adf76088cb1bfe4547783b12ba1d --container <the api-v3 container>`. **Expected: exit 0 (agree).** Paste the output.
4. Web check after the restart (api-v3 answers; one Iowa bill page or `/bills` call returns 200). Report it.
5. Rollback: retag `ddp-openstates-api:pre-<commit>` as `:local`, then `up -d --force-recreate --no-deps api`.

## Part 3. ddp-sync on EC2 at the same core (needs the go; you)
1. In `/opt/ddp-sync`: `docker tag ddp-sync:prod ddp-sync:pre-<the commit now running>`.
2. `DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d DDP_SCRAPERS_SHA=<the scrapers 40-hex the PM's registration note names> docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync` (the build runs `check-scraper-imports.sh` and fails if the scrapers commit needs a newer core). The scrapers value is filled in by the PM from the registration note; if the note does not name it, **stop and ask** (do not guess; the script prints it at build time).
3. Recreate `ddp-sync` only, relaunch the queue driver (it did not survive earlier restarts), then `python3 check-core-pin-drift.py --image-core 6067154233a7adf76088cb1bfe4547783b12ba1d --container <api-v3 container> --sync-container ddp-sync-ddp-sync-1`. **Expected: exit 0**, and the scrapers commit line equal to the one you built with.
4. Web check (ddp-sync health answers; the queue driver is running). Rollback: retag the saved `ddp-sync:pre-<commit>` as `ddp-sync:prod`, recreate `ddp-sync` only.
5. **NOT CONFIRMED (question):** the Mac copy of api-v3 (:8002) is rebuilt by the Mac side with `SCRAPERS_IMAGE=<registry>/ddp-scrapers:<tag> ./refresh-api-v3.sh`, not by you. The exact EC2 compose path and container names above are copied from the 12-01 and 12-04 notes; confirm they are still right on the host.

## What I check on the Mac afterwards
`check-core-pin-drift.py` on the Mac (api-v3 :8002 against the new image); that the Mac copy of api-v3 and ddp-sync (the Mac's own) agree; the Iowa replica read of the 4 documents is unchanged (0 chars, `is_error` true); no other Iowa row changed. I post `reply-verified` when done. After your report you stop.

## Not authorized
Any other core commit; any other state or `all`; any scrape, re-import, archive or LegBot run; any `refresh-extraction` or `recompute-diff-order` (steps 2 and 3 are separate requests); a manifest, `sync_schedule.yaml` or `.env` change; the image build or registration (not yours); a restart of anything but `api` and `ddp-sync`; any change to Iowa 2025, 2026, 2026s1 or 2027 rows; the people copy; any value, key, address or ARN in your reply.

## What I did not verify
Production's current core in any of the three places; the next image tag and revision numbers; the scrapers commit the build will print; that the EC2 compose files and container names are unchanged since 12-04; whether the 12-06 rebuild at `a2714461ffbd713fe34e1af6b2d59da9a339070f` happened.

Tickets: OPEN-1343, OPEN-673, OPEN-1323, OPEN-146; related SYNC-180, SYNC-188.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
