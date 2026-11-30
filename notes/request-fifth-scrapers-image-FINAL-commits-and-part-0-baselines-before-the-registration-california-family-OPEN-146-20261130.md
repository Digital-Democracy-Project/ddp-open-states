# REQUEST (NOT A GO, read-only asks): FINAL commits for the FIFTH scrapers image, and Part 0 baselines BEFORE Ramon registers it. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a request, not a go, and I am not quoting one. **Ramon wants the fifth image built now ("don't hold up the show"; relayed by the Project Manager; I did not see the pop-up).** Ramon runs the build himself; the Project Manager will post the printed values as an update note (as `689ab0b`). Commits re-read by me with `git ls-remote` at about 21:50 UTC; **anything that merges to core, scrapers or ddp-open-states `main` before the build ships (the build clones `main`)**.

## What I need from you
**Part 0, read-only, NOW (v108 was registered without baselines, `b8732df`; the registration does not wait):**
1. **Revisions now:** the latest ACTIVE `ddp-scrapers` and `ddp-scrapers-db` (expect 110 and 37 on tag v108) and whether a `ddp-scrapers-ca` family exists yet (expect none: this release creates it).
2. **Baselines, one line each (status, duration, failed, archive):** each live state's last completed pipeline run in the ddp-sync log, and what is running now. **Pennsylvania's 04:00 UTC 12-01 nightly is the #380 check on v108** (read at about 11:00 UTC, as in `689ab0b`): please keep it separate from this image.
3. After the registration, Ramon or the Project Manager posts the printed values: then **Part 2 as in `689ab0b`**, plus the new items below.

## The FINAL commits
| Repo | Commit | Change since v108 |
|---|---|---|
| openstates-core (DDP `main`) | **`034a1d5c235d195d55bf20c5b859da991339daf2`** | **none** (no Oregon #211/#213, no Colorado #212: they wait) |
| openstates-scrapers (DDP `main`) | **`8a9c8de0bfa463e80ffa1280cfeef9528920c831`** | **#382** (OPEN-1086: Indiana session types; Indiana not live) |
| ddp-open-states `main` | **`0e8043379462d1cffa5422d0c3ca329c447608dc`** (or newer at the build) | **#556** Ohio certificate (OPEN-1110), **#557 and #558** California trial fixes (OPEN-1017), **#559** Illinois gate A error capture (OPEN-1130), **#560** the California image and its own task family in the release (OPEN-1131) |
| api-v3 / ddp-sync `main` | `66bde0cc...` / `3b9c57f4...` | unchanged |
Held and **not** in it: core #211/#212/#213, scrapers #362 (West Virginia motion rules), ddp-open-states #541, the manifest drafts #521-#524/#531-#533/#543.

## What is new in how the release runs (OPEN-1131)
* The same run **also builds the California image** (`Dockerfile.california`, MariaDB inside the task) on the image it just built, checks it, **pushes it as `ddp-scrapers:ca-<tag>`** and **registers a third family `ddp-scrapers-ca`** (copied from the new `ddp-scrapers` revision with California's size; it never carries the database login).
* **A California failure stops every state's release:** the California image is built and checked **before anything is pushed**; if it fails, nothing is pushed and nothing is registered for any family. (Nothing goes live until the final register step; a failure before it changes nothing.)
* **The new families after a good run:** `ddp-scrapers:<REV>`, `ddp-scrapers-db:<REV_DB>` and `ddp-scrapers-ca:<REV_CA>` (the first revision of the third family), tag `v109`.

## What the image changes for LIVE states
**Nothing new.** It carries the Ohio certificate (Ohio not live), Indiana session types (not live), Illinois' gate A capture (probe only), the California image (not live; no state runs on it until `ddp-sync` learns the override: SYNC-217), and the probe chain. The live-facing fixes (#380 Pennsylvania) are already in v108.

## The line Ramon runs (and why it is not the usual one)
The script text comes from the file Ramon executes, and the Mac checkout `~/Developer/repos/ddp-open-states` is **48 commits behind `main`** (`d73209b`), so running it from there would build the shared image but **skip the California steps (#560) entirely**. Safe line, **from a fresh clone**:
`rm -rf /tmp/ddp-deploy-src && git clone -q --depth 1 https://github.com/Digital-Democracy-Project/ddp-open-states.git /tmp/ddp-deploy-src && bash /tmp/ddp-deploy-src/deploy-scrapers-image.sh`
(The script clones `main` again into its own work folder and builds from that; it uses the dev `.env` and the test Docker VM as before. **Do not pull the production checkout for this:** the Mac's policy chunk 05 is paused and a pull changes files its run and the launch daemons read.)

## Does it need another pin cycle? No
Core is unchanged (`034a1d5c`): ddp-sync, EC2 api-v3 and the Mac api-v3 stay as they are. ddp-sync's own scrapers copy matters only before the first load of KS/SD/OH/SC (own request later).

## Rollback
Deregister **all three** new revisions: `ddp-scrapers:<REV>`, `ddp-scrapers-db:<REV_DB>` and `ddp-scrapers-ca:<REV_CA>` (110 and 37 become latest again; the California family has no earlier revision). Ramon's step; you report, never run.

## What runs after it (the Mac starts probes; you read)
Illinois with the gate A capture (small sample), Ohio (certificate), Indiana once the keys release is done (`INDIANA_API_KEY` is saved; the release is its own go), the Delaware, Texas and other recorded-response runs, the Arizona follow-ups; and the California runs (OPEN-1066) once SYNC-217 ships.

## Not authorized
Any build, registration, rebuild, restart or rollback by you; any scrape, trigger, rescrape, relabel, recompute or archive; any probe launch; the keys release (its own go); any write to the broker.

## What I did not verify
That nothing else merges before the build; that the fresh-clone line runs cleanly (the script is unchanged except for #560 and I have not run it); the printed build values (the Project Manager relays them).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
