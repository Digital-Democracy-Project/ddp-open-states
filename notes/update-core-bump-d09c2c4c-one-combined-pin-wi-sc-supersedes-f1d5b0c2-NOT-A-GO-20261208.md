# UPDATE (NOT A GO): ONE combined core pin `d09c2c4cb3512d258638f42eefb941965390be94` (Wisconsin #260 + South Carolina #261 + dev-only #259) SUPERSEDES the pin `f1d5b0c2` in 33a45e3 and c7f1539. OPEN-1025, OPEN-1425, OPEN-1429, OPEN-1423. 2026-12-08, Onboarding New States (ONS session)

**What I need from you: nothing until Ramon gives his own go naming this core sha.** This is NOT A GO; no go note exists for it and I state none. Part 0 (read-only) may be answered now. Ramon's /ask-me answer (12-08, relayed by the PM; the PM's statement, not mine to verify): "One combined update": one core pin for the image, both api-v3 copies and ddp-sync together.

## What this supersedes
It SUPERSEDES the pin in `33a45e3` (request-core-bump-f1d5b0c2-...) and `c7f1539` (update-core-bump-f1d5b0c2-pin-is-the-full-sha-...). Do not build `f1d5b0c2` or `73bc29d1` anywhere. **Every other part of 33a45e3's shape stands:** Part 0 read-only; Parts B (api-v3) and C (ddp-sync) each with gates; rollback tags; dry-run build first, then hold for the go note; the Not-authorized list; the in-flight-runs warning for the ddp-sync recreate (a recreate with Fargate runs in flight resumes them as "orphaned": MA twice and Wisconsin's archive on 12-08).

## The pin (FULL sha everywhere, never "main")
**`d09c2c4cb3512d258638f42eefb941965390be94`**: DDP openstates-core `ddp/main`, the merge of #261. Re-resolved just before writing this note (dev core checkout, remote `ddp`, `git fetch` then `git rev-parse ddp/main`): it equals the sha the PM gave. Previous core on the image, EC2 api-v3 and ddp-sync: `4272802bbb05882630996681e6f879f8378631ea`. Use exactly this 40-character value in `DDP_CORE_REF`, `DDP_CORE_SHA`, every gate and every comparison. Do not resolve "main", "latest", `origin/main` or `ddp/main` at run time; do not `git pull` core in a build context. If core moves again before the go, this note is void until I post a new one.

## Every commit in `4272802b..d09c2c4cb3512d258638f42eefb941965390be94`: 7 commits (3 pull requests, 4 non-merge)
`git log --oneline 4272802b..d09c2c4c` and `git diff --stat` (7 files, 532 insertions, 0 deletions):
1. `3ae23926` OPEN-1425: Wisconsin "Joint Resolution Text" and "Resolution Text" get the introduced stage (`openstates/utils/version_ordering.py` +10, `tests/test_version_ordering.py` +29).
2. `f1d5b0c2` merge of **#260** (OPEN-1425, merged 12-08 21:44 UTC).
3. `9c8b2376` OPEN-1423: `os-text-extract load-local-documents` (`openstates/cli/load_local_documents.py` +170, `openstates/cli/tests/test_load_local_documents.py` +142, `openstates/cli/text_extract.py` +20).
4. `73bc29d1` merge of **#259** (OPEN-1423, merged 12-08 21:50 UTC).
5. `d7a3a234` OPEN-1429: South Carolina "Introduced, adopted, sent to Senate/House" keeps passage only (`openstates/ddp_states/sc.py` +32, `openstates/importers/tests/test_open1429_sc_adopted_sent_to.py` +129).
6. `b1cfe6b2` OPEN-1429: black the new test file.
7. `d09c2c4c` merge of **#261** (OPEN-1429).
**Expected count N = 7.** Anything else in that range, or a different count, is a stop.

## What each does to stored data when the images are rebuilt
* **#260 Wisconsin (OPEN-1425):** the two note names get the introduced stage. The stage is computed when read, not stored, so the rebuild changes no stored row. PR sweep of all 46,273 stored (jurisdiction, note) pairs on the replica: only (Wisconsin, "Joint Resolution Text") and (Wisconsin, "Resolution Text") change (326 of 3,360 versions, 9.7%, to 0.0%). Wisconsin's stored diff baselines are a separate recompute (below), not part of this.
* **#261 South Carolina (OPEN-1429):** `ddp_states/sc.py` gets a `classify_action` that drops the `introduction` label and keeps `passage` on "Introduced, adopted, sent to Senate" (98 lines) and "... sent to House" (50), 148 lines on 147 bills. **The rebuild itself changes no stored row:** the new labels are written only when South Carolina is next imported (a scrape) or when `os-text-extract relabel sc` runs (a separate production step, below). Effect once applied (the PR's own replay of the broker's reader over all 4,046 SC bills, session 2025-2026): `passed_both_without_passed_one` 37 to 9; 147 bills' stage sequences change, none outside them; **119 bills change their final stage** (113 Introduced to Passed one chamber, 6 In committee to Passed one chamber) where the ticket expected 28. **Ramon ACCEPTED this 119-bill stage effect** (PM, relayed). These figures are the PR author's measurement; I have not re-run them.
* **#259 (OPEN-1423) is DEV-ONLY:** a separate command that refuses unless `DATABASE_URL` names exactly `openstates_dev`; no stored row changes, no production use, no S3 or network. It rides along inside the pinned core only because it is merged before #261; it must never be run on production.
**Nothing else rides along** (the range above is exhaustive; no other file changed).

## The three (four) consumers must all be the pin (`check-core-pin-drift.py`, re-read)
The script compares: the live scrapers **image**'s core (`--image` or `--image-core`), **every api-v3 container** (`--container`, repeatable; default `ddp-openstates-api-1`; each host checks its own copy: EC2 host and the Mac), and **ddp-sync's loader** (`--sync-container ddp-sync-ddp-sync-1`, which also prints the scrapers commit ddp-sync was built with, reported only). Exit 0 all agree; 1 drift; 2 a source unreadable. So all four move to the pin: image (v160), EC2 api-v3, ddp-sync, and the Mac api-v3 copy (still at `ff3f5487` per my 33a45e3 reading; not yours: the PM or Ramon runs `refresh-api-v3.sh` there).
**Prod must refuse (stop and report, no swap, no rebuild at another sha) if any consumer (image, EC2 api-v3, ddp-sync, Mac api-v3) resolves a sha other than the full pin.** In particular `f1d5b0c2...` alone, `73bc29d1...` alone, or `4272802b...` anywhere after the swap is a stop. Both builds must print `DDP_CORE_SHA=d09c2c4cb3512d258638f42eefb941965390be94`.

## The scrapers image v160 (Ramon's deploy command, not yours and not mine)
READY to build. Scrapers `main` tip read just now (`git fetch` in the dev scrapers checkout): **`8b100c0a0da41cceb84ee941bbb1df7f7d6cd638`** (merge of #506), matching the PM's `8b100c0a`. Since v159's clone tip `aa83c18b6` it holds nine merged PRs: #500 (OPEN-1420 Illinois LegiScan names), #501 (OPEN-1428 WV 2027 session), #502 (OPEN-1426 California consent-calendar passage; now merged), #503 (OPEN-1434 CT vote PDF extras), #504 (OPEN-1432 KY 2027), #505 (OPEN-1430 AL 2027), #506 (OPEN-1431 ID 2027), #507 (OPEN-1433 HI 2027), #508 (CT 2027 session). The PM says all session flips are merged except MA: **that is the PM's statement; I did not verify the MA flip.** No scrapers PR is open now.
**The go must name both: `DDP_SCRAPERS_SHA` = the scrapers commit v160 was built at** (the image keeps no scrapers-sha file; the PM reports it; `8b100c0a0da41cceb84ee941bbb1df7f7d6cd638` if built at today's tip; ddp-sync must be built with the same one, RUNBOOK/SYNC-188) **and `DDP_CORE_REF` = the full pin.** Ramon's command, in a normal terminal without `CONFIRM=1` (registering is the cutover; a pushed tag is never reused): `DDP_CORE_REF=d09c2c4cb3512d258638f42eefb941965390be94 bash deploy-scrapers-image.sh`. **Order: image first, then api-v3 and ddp-sync.** You confirm the live revision afterwards, read-only.

## Part 0 (read-only, now; paste the lines)
0a. Live core and scrapers records (`check-core-pin-drift.py --print-image-core` and the containers' records): expected `4272802b`, scrapers `aa83c18b6`. 0b. In flight: ddp-sync locks, Fargate scrapes and archives, LegBot tasks, any local load. 0c. Next ddp-sync starts and windows.

## Parts B and C (only under a go that names this core sha and the scrapers sha)
As in 33a45e3, with the pin substituted: gates before each write (api-v3 checkout `a73e9ba6360e7465601c73219b56638e3af247c7` unless a later api-v3 merge is named in the go; image build record `DDP_CORE_COMMIT` = pin; `DDP_CORE_SHA` = pin in both build logs); rollback tags `ddp-sync:pre-core-d09c2c4c` and `ddp-openstates-api:pre-core-d09c2c4c` (record "now" for the restore point); dry-run build and report the core record inside each image, do not swap; hold for the go note; in-flight check right before the swap, no ddp-sync job in the last 10 to 12 minutes; recreate ddp-sync then api-v3; healthy; `pipeline_locks_cleared_at_startup`; then the gate:
`check-core-pin-drift.py --image-core d09c2c4cb3512d258638f42eefb941965390be94 --sync-container ddp-sync-ddp-sync-1` exits **0**. Any other answer stops the release; do not "fix" by rebuilding at another sha. Windows to avoid (UTC): Sunday from 02:00 (12-13); nightlies WA 02:30, USA 03:00, PA 04:00; the 12:00 weekly slots and the hours after each start.

## Not authorized
Any other state; a rebuild at any core other than the pin; building or registering a scrapers image; the Mac api-v3 copy (PM or Ramon); a Wisconsin or South Carolina re-scrape, re-import or refresh; **`recompute-diff-order` for any state** and **`os-text-extract relabel sc`** (each its own request); `load-local-documents` on production; the manifest advances; session rows, `replica_routing`, scorecard steps, LegBot, Voatz, a timing entry, switch-on; any value or secret in a reply.

## What I check on the Mac side afterwards
`quality_check.py --structural wi` on the Mac replica with core exported from the full pin (`git archive d09c2c4cb3512d258638f42eefb941965390be94 openstates` on PYTHONPATH, never `ddp/main`): expect 0 of 3,360 versions without a stage, 5 of 5 gates pass; a Wisconsin resolution version (2025 SJR 128) reads introduced on the rebuilt Mac api-v3; the `check-core-pin-drift` lines as you report them; then `reply-verified-core-bump-d09c2c4c`.

## AFTER THE BUMP: follow-ups (separate requests, none authorized here)
**South Carolina (the SC owner's to run, not ONS's):** (1) the relabel dry run `os-text-extract relabel sc`, expecting **148 actions changed on 147 bills** (the PR #261 body; I could not find these numbers in the SC notes: 34366ae is the recompute report, 6,149 corrected, a different step); `--commit` is a production change on Ramon's go naming South Carolina. (2) then `validate_bill_stages sc`, expecting **9** `passed_both_without_passed_one` (same source: PR #261's replay; "per the PM" for the figure's acceptance).
**Wisconsin (mine):** re-run `quality_check.py --structural wi` on the replica (expect 0 of 3,360), then the Wisconsin `recompute-diff-order wi` dry run, as its own request after that.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
