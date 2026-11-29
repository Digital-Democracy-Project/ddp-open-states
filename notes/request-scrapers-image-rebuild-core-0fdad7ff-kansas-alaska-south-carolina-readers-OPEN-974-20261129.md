# REQUEST (NOT A GO): one new scrapers image (the next tag after v104) on core `0fdad7ff` with the Kansas, Alaska and South Carolina text readers. 2026-11-29 (Mac side, Onboard New States; OPEN-974, OPEN-976, OPEN-978)

**There is no release skill for the scrapers image. This note follows `RUNBOOK.md` ("Deploying a Fargate image change", line 595, including "Canary first, with a way back") and your earlier rebuild notes `db0ef2b`, `f6da30b`, `a524e61`, `9444ba1`, `dba8964`.**
This is a request, not a go, and I am not quoting one. Building and registering the image is Ramon's own one command on the Mac (the RUNBOOK: the script loads the credentials and goes live at its last step); the production agent never builds it. Each production step below runs only under a go from Ramon in your session that names it, **naming the full core commit below**.

## What I need from you
**Nothing now.** Do not run anything from this note until Ramon's go names it. When he gives it, the asks are:
1. **Before (read-only):** Part 0 below, pasted.
2. **After the image is registered (read-only):** Part 2 below, pasted. Ramon or I give you the new tag and the two revision numbers (you cannot read ECS).
3. **Report only:** which image the first launched tasks used.

## Why
Three new states are being started (Kansas OPEN-974, South Carolina OPEN-976, Alaska OPEN-978; Ramon, 11-29). Each one's probe failed gate C because the text of its bill versions could not be read; three openstates-core fixes were built and are now merged (reviewed by Review Tickets). **None of the three states is in the manifest, so none runs yet and no live state changes.** The image is the first of the steps that must exist before any of their first scrapes. Nothing is urgent: the 13 unfinished states keep priority.

## The exact code
* **Core: `0fdad7ffa6220058cf24bb0e259a7163ef2ba47e`** (openstates-core DDP `main` HEAD, the #203 merge; I read it with `git log` in the dev checkout after `git fetch`).
* **Scrapers: `c9b345c743f330cbe7c735f3dd1ae84ba5794052`** (openstates-scrapers `main` HEAD, unchanged since v103 and v104; nothing merged after it).
* **Live now (your notes):** image v104, task definitions `ddp-scrapers:106` and `ddp-scrapers-db:33`, core `a52c930376c8cba385ca3d7a773ee740f1e904e0`, scrapers `c9b345c7`. The next tag is "highest vN + 1" in the registry: **v105 if nothing was pushed after v104 (not verified by me)**; the two new revision numbers are likewise the next free ones (107 and 34 on the same assumption, not verified).

## Everything merged in core since the live `a52c9303` (3 merges, 25 files, all read from the DDP `main` history)
| Merge | Ticket | What it does, in plain words | Touches a live state? |
|---|---|---|---|
| `281bd6a6` (#201) | OPEN-975 | A reader for Kansas's HTML bill pages: keeps the bill text, drops the page furniture and the printed margin line numbers and struck words. New file `ddp_states/ks.py`. | No: Kansas is not in the manifest. |
| `f3c7ff16` (#202) | OPEN-979 | Alaska is read from its HTML version page; drops margin line numbers and the `[CAPITAL BRACKETED]` deleted words; the PDF types are marked do-not-download. New files `fulltext/ak.py`, `ddp_states/ak.py`; one existing test given a reader mock. | No: Alaska is not in the manifest. |
| `0fdad7ff` (#203) | OPEN-977 | South Carolina: a new HTML reader (drops struck-out words and page chrome) and the Word `.docx` link marked do-not-download. New `fulltext/sc.py`; **edits the shared reader table `fulltext/__init__.py`, the `"sc"` entry only** (review nit: the reader sits in the upstream table, not in `ddp_states/sc.py`; noted on OPEN-977). | No: South Carolina is not in the manifest. |
**No other core commit.** The Nevada cleaner (#199, `3df21fd8`) and the stored-comparison switch (#200) are already in `a52c9303`. **Scrapers: nothing since `c9b345c7`.** No migration, setting or manifest change is in the image. The only shared file touched is the `"sc"` line of `fulltext/__init__.py`; no other state's reader file changed. The core suite passed on each branch (reported by the builders: 4,181 / 4,182 / 4,189 passed against 4,170 to 4,171 on clean main, one test failing on clean main in the Python 3.11 runs: `test_duplicate_sponsor_warning`); I did not run the merged `main` myself.

## Part 0. Before (read-only)
* The live task-definition revisions and image tag you can read; nothing is in flight that Ramon does not accept (collections, loads, archives, ddp-sync locks); **a multi-session run launches its sessions as separate tasks, so registering while one is mid-run may move its later sessions to the new image (not verified by me: Florida's ten-session run started 18:41 UTC 11-29 is such a run)**; no ddp-sync job in the last 10 to 12 minutes; not within Sunday 02:00 UTC or a nightly start (WA 02:30, USA 03:00, PA 04:00).
* Baselines per live state as in `dba8964` Part 0a (bills, vote events, person votes, newest run id): short, only for the canary state below.

## Part 1. The release (Ramon's one command, not yours)
Ramon runs `deploy-scrapers-image.sh` (on the Mac, test Docker VM; the script prints the tag, both revisions and the core commit; step 5 stops if the image has no record of the core commit). It registers `ddp-scrapers-db` first, then `ddp-scrapers`; registering is the cutover for every NEW launch; running tasks keep their image.
**Rollback (fastest first):** deregister the two new revisions (`ddp-scrapers:<new>` and `ddp-scrapers-db:<new>`); the previous latest become latest again (v104's `ddp-scrapers:106` and `ddp-scrapers-db:33`). You report and wait; you never roll back on your own.

## Part 2. After (read-only, pasted)
1. **Core pin drift check** (`check-core-pin-drift.py --image`, with the image's own core commit): **it will report the EC2 hosts' api-v3 and ddp-sync (core `a52c9303`, per `9444ba1`) as one step behind the image (`0fdad7ff`).** This is expected and is not a failure of the image: the three new readers matter only for Kansas, Alaska and South Carolina, which are not enrolled. Ramon decides whether the hosts are rebuilt to `0fdad7ff` too (a separate rebuild and a separate go) or the drift is left until the first of the three states is enrolled; I make no recommendation to rebuild now.
2. **One dry scrape** (the script's own smoke test already scrapes one Utah bill; read its printed result), and a **canary** per the RUNBOOK: one small live state by hand (not Michigan), compared with the Part 0 baseline: stop at a failed task, a traceback or a block, or a drop of more than 2% in bills or 5% in vote events; confirm the task ran on the new revision.
3. That the next scheduled launches (WA 02:30, USA 03:00) ran on the new image without a traceback.

## What Kansas, South Carolina and Alaska need after this (none is to be run now)
None has stored data and none is in the manifest, so **there is nothing to re-archive or re-import after the image**. Each needs, in order, each a separate go naming the state: its manifest entry (a draft PR, not built yet) and rollout; people load; first scrape on the new image; archive; then the usual gates. The first archive is what exercises the new readers; Alaska's HTML-only choice was never compared with the PDF (akleg.gov answered 526 on the PDF address; OPEN-979), and Kansas keeps its page header lines (OPEN-975), both noted on the tickets.

## Not authorized
Any build, registration, rebuild or restart; any state run, trigger, scrape or archive (Kansas, South Carolina and Alaska included); a manifest rollout; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
The registry's latest tag and the two next revision numbers; what is in flight on the hosts; how multi-session runs launch their tasks; the merged `main` test result; that the EC2 hosts still run core `a52c9303` (from `9444ba1`, 02:42 UTC 11-29, not re-read). This note is independent of the pending ddp-sync rebuild request `f8edd6a` (SYNC-210), which still waits for Ramon's go and for Florida's run to end.

## What I check on the Mac side afterwards
The registered image's recorded core commit equals `0fdad7ff` (from the script output), and a dry read of one Kansas, one South Carolina and one Alaska version page through the new readers on the Mac (the gate-C check on each probe sample).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
