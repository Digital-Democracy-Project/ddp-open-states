# REQUEST (NOT A GO, read-only asks): FINAL commits for the FOURTH scrapers image, and Part 0 baselines BEFORE Ramon registers it. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a request, not a go, and I am not quoting one. **Ramon decided today (relayed by the Project Manager; I did not see the pop-up): "let's go with the fourth image so we don't hold up the show. oregon will go in another image later".** Ramon runs the build himself (`deploy-scrapers-image.sh`, which registers the new revisions by itself at the end, as for v107); the Project Manager will post the printed values as an update note, as `341d60d`. Commits re-read by me from the remotes with `git ls-remote` at about 19:50 UTC; **anything that merges to core, scrapers or ddp-open-states `main` before the build ships (the build clones `main`)**, so I ask nobody to merge until it is built.

## What I need from you
**Part 0, read-only, NOW (before the registration; the third image was registered without baselines, `341d60d`):**
1. **Revisions now:** the latest ACTIVE `ddp-scrapers` and `ddp-scrapers-db` revisions (expect 109 and 36 on tag v107).
2. **Baselines, one line each (status, duration, failed, archive):** each live state's **last completed pipeline run** (ddp-sync log: PA, WA, UT, AZ, NE, LA, NM, MA, FL, NC, AL and the rest of the manifest that ran in the last 24 hours), the **Rhode Island and Wyoming canaries** (as `bfa29aa`), **Washington's 02:30 UTC run**, and what is **running now** (MA `ma-2fa08de42ce6` and Florida's session jobs, which resolve to the revision they started on).
3. After the registration, Ramon or the Project Manager will post the update note with the printed tag and revisions: then **Part 2 as in `341d60d`** (revisions live, core record, which image the first launched tasks used, any traceback, rollback reported not run).

## The FINAL commits
| Repo | Commit | Note |
|---|---|---|
| openstates-core (DDP `main`) | **`034a1d5c235d195d55bf20c5b859da991339daf2`** | **unchanged since v107**: **no Oregon core #211/#213**, no Colorado #212 (they wait for a later image) |
| openstates-scrapers (DDP `main`) | **`0d5bc11fb97c909b7c05895e0df1e688f2382202`** | was `2f90eefd`; **#380** (OPEN-1124: PA Bill History export request sends the browser User-Agent; merge `2a7807a2`) and **#381** (OPEN-1059: South Dakota session start dates; merge `0d5bc11f`; SD not live) |
| ddp-open-states `main` | **`04d70e2536b28dde2d76c86257bdd8047f60c6d4`** (or newer at the build) | the probe chain #550, #548, #549, #552, #551, #553, #554 (`--record-responses`, error capture, vote pages, redirects, own-site host, gate A session diff, govbot suffix); **no ddp-open-states #541** (Oregon diff cleaner waits) |
| api-v3 / ddp-sync `main` | `66bde0cc...` / `3b9c57f4...` | unchanged |
**The Ohio certificate (OPEN-1110) is in the image only if its PR has merged before the build; the build does not wait for it.** A builder is on it (public certificate only).

## What the image changes for LIVE states
* **Pennsylvania (#380):** the Bill History export was refused 403 every night since 11-17 (non-browser agent), so the incremental walk never engaged (OPEN-1124): 14 full walks of about 7 hours. With #380 the first PA nightly on the new image should log `PA OPEN-574: export of ... lists N bills, M changed since ...`, no `doing a full walk`, and finish in minutes. **Check it on the first nightly after the image is live** (not measured on production).
* Everything else live-facing is already in v107. No other live state is touched.

## Does it need another pin cycle? No
**Core is unchanged (`034a1d5c`)**, so ddp-sync, EC2 api-v3 and the Mac api-v3 stay as they are (rebuilt at `034a1d5c` today, `a55fc1d`). ddp-sync's own scrapers copy (`DDP_SCRAPERS_SHA=2f90eefd`) matters only for states that import in ddp-sync's container (Kansas, South Dakota, Ohio, South Carolina) and only before their first load: it moves to the new scrapers commit then, in its own request. No rebuild is asked now.

## What runs after it (nothing starts by building; the Mac starts probes, you read them)
The Illinois probe with error capture (`--sample-bills 3`; the saved error body is unredacted: look at one file before sharing), the Arizona vote-tally run (`--record-responses 40 --save-pages` with 8 `apps.azleg.gov` URLs), the Delaware, Texas, Wisconsin, Minnesota and New Jersey `--record-responses` runs, the 15b saved-pages runs (Louisiana fresh 20 bills, Mississippi/North Dakota vote pages), the Kansas rerun, Ohio once its certificate is in, West Virginia once the site answers, and the 2027 sweep 2 (about 12-14 Dec).

## Rollback
Deregister the new `ddp-scrapers:<REV>` and `ddp-scrapers-db:<REV>` (109 and 36 become latest again). Ramon's step; you report, never run.

## Not authorized
Any build, registration, rebuild, restart or rollback by you; any scrape, trigger, rescrape, relabel, recompute or archive; any probe launch (the Mac launches probes); the keys release and the manifest rollout (each its own go); `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That #380 fixes Pennsylvania in production; that nothing else merges before the build; what is running in ddp-sync right now; the printed build values (the Project Manager relays them).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
