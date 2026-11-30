# REQUEST (NOT A GO): REFRESHED final commits for the THIRD scrapers image. **Build the image now** (Ramon's one command; his go comes in your session naming this note). Replaces `7514b39`. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a request, not a go, and I am not quoting one. **Where this note names a commit, this note wins over `7514b39`** (scrapers `main` moved). Everything else in `7514b39` stays as written: the keys release (names check, grant, grant check `allowed`, release), the rollback to `ddp-scrapers:108` / `ddp-scrapers-db:35`, the ddp-sync rebuild, the two api-v3 copies, the manifest rollout "pull first, then the script", and "Not authorized". Re-read by me from the remotes with `git`/`gh` at ~12:10 UTC.

## What I need from you
**Nothing now.** When Ramon's go names this note: Part 0 read-only baselines first, then (after his tag and revisions) Part 2 read-only, and say which image the first launched tasks used (as `93c8d4b`). **Ramon's one line: build the image now** (`deploy-scrapers-image.sh`; Mac idle; he picks the time).

## The FINAL commits (40 chars)
| Repo | Commit | Change since `7514b39` |
|---|---|---|
| openstates-core (DDP `main`) | **`034a1d5c235d195d55bf20c5b859da991339daf2`** | none |
| openstates-scrapers (DDP `main`) | **`2f90eefdb97782556e9b0071ad780bd8a062f841`** | was `27c910c0`; **36 commits ahead**, merges **#367 to #379** |
| ddp-open-states `main` | **`37d7a5f29b2dccbe1dc6ee1e2433e8f1ea2e008e`** | none (#548 to #551 are open and held for the FOURTH image; this stays pinned) |
| api-v3 `main` | `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` | none |
| ddp-sync `main` | `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` | none |
(ddp-agents `main` `eaf5889b0e9cd1c105405492fa5e90524a265848` and ddp-broker-py `main` `57a9719c1b13e7395fef6a9d587b989947d8d201` are named for the record: **neither is part of this image.**) The build clones core and scrapers `main` when it runs: anything merging before then ships; I name new commits here first. The script prints the core commit it recorded (must equal `034a1d5c…`); I prove the scrapers commit on the Mac by `git diff --stat --diff-filter=d 2f90eefdb97782556e9b0071ad780bd8a062f841` against the image's `/opt/openstates-scrapers`. **ddp-sync's `DDP_SCRAPERS_SHA` becomes `2f90eefd…`** (not `27c910c0`); `DDP_CORE_SHA` stays `034a1d5c…`.

## New in scrapers since `7514b39` (merge titles; read by me, not re-diffed)
#367 TN scrape_bill guard (OPEN-1036), #368 SC chamber cell (OPEN-1109), #369 + #376 Arkansas 2027 active from pre-filing, end placeholder 2027-05-31 (OPEN-1114; **end date not given by the legislature**), #370 + #372 New Hampshire skips and aborts (OPEN-1040), #371 TN vote panel (OPEN-1115), #373 + #374 + #375 West Virginia (OPEN-1117..1119), **#377 Louisiana simple Senate resolutions pass by majority present and voting; #378 Louisiana House resolution result taken from the clerk's stated outcome (OPEN-1120)**, **#379 Maryland 2027 session active from its start date, 2026 stays active (OPEN-1098)**.
**Touches a LIVE state:** **Louisiana** (#377/#378: result of some resolution votes; replica measure by the builder: SR 4 flips, HR 3 flips), **Maryland** (#379: sessions flag). TN, SC, AR, NH, WV are not live (not measured by me whether any is in the manifest). Plus those of `7514b39` (Arizona, Utah, New Mexico).

## New: timing and rescrape needs after the build
* **The image must be live before 2027-01-13** (Maryland's 2027 session becomes active on its start date; Ramon's decision: 2026 stays active until the override window ends; the end date for 2026 is not confirmed).
* **Louisiana:** the corrected resolution results reach stored data only after a rescrape of Louisiana's 2026 session and the broker's re-link (a production step on its own go, dry run first; not part of this note).
* **Arkansas / Maryland sessions:** the session flags act on the next scheduled scrape; no data step needed beyond that. Session rows in the broker are a separate ticket step (OPEN-1114, OPEN-1098).
* No migration, setting or manifest change in the image; no state is run by building it.

## Not authorized
(unchanged from `7514b39`) Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive, relabel or recompute; a manifest rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker; any rollback.

## What I did not verify
That nothing else merges before the build; each PR's contents beyond title and ticket; which of TN/SC/AR/NH/WV are in the manifest today; what ddp-sync and the EC2 api-v3 run now; that the Mac is idle at the build.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
