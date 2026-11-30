# REQUEST (NOT A GO, read-only asks): FINAL commits for the SIXTH scrapers image (v110), which is also the keys release; Part 0 baselines BEFORE Ramon runs it; the three rollbacks. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a request, not a go, and I am not quoting one. **The sixth image is built by Ramon's step 4 of `9ca0312` (the keys release): `deploy-scrapers-image.sh` always builds the next tag from `main`, so the run that puts `INDIANA_API_KEY`, `NEW_YORK_API_KEY` and `DC_API_KEY` on the `ddp-scrapers` task definition is also image v110.** Steps 1 to 3 of `9ca0312` (names check, read grant, grant check `allowed`) come first, Ramon's. Commits re-read by me with `git ls-remote` at about 23:50 UTC; **anything that merges to core, scrapers or ddp-open-states `main` before the run ships (the build clones `main`)**; I will name any change here first.

## What I need from you
**Part 0, read-only, BEFORE the run (v108 and v109 were registered without baselines; this one should not be):**
1. **Revisions now:** the latest ACTIVE `ddp-scrapers`, `ddp-scrapers-db` and `ddp-scrapers-ca` (**read from the Mac at about 22:33 UTC: 111, 38 and 1 on v109**; say if your own read, if any, differs).
2. **Baselines, one line each (status, duration, failed, archive):** each live state's last completed pipeline run in the ddp-sync log, **Pennsylvania's 04:00 UTC 12-01 nightly (the #380 check, on v108/v109), Washington's 02:30, Rhode Island and Wyoming canaries**, and what is running now.
3. After the run, Ramon or the Project Manager posts the printed values: then **Part 2 as in `9b49c6a`**, plus **the new `ddp-scrapers` revision's secret NAMES** (expected: the three names plus the earlier entries; **no `RDS_*` name on `ddp-scrapers` or `ddp-scrapers-ca`**; I read them from the Mac too).

## The FINAL commits (as of now)
| Repo | Commit | Change since v109 |
|---|---|---|
| openstates-core (DDP `main`) | **`034a1d5c235d195d55bf20c5b859da991339daf2`** | **none** |
| openstates-scrapers (DDP `main`) | **`6979c84dbe37645fec229cc7c68d67f9f655530f`** | **#383** (OPEN-986: Alaska reader of the journal pages' named voters; Alaska is paused and not live) and **#384** (OPEN-1133: Delaware yields per bill identifier, so the probe's sample cap works; Delaware not live) |
| ddp-open-states `main` | **`5f71fd190da9aa82c92a6c3a9f2af2afab9a4e95`** (or newer at the run) | **none** since v109 (it was built at this commit); **not yet merged: OPEN-1134 (probe records FTP data ports; State Specific Handling is building it)** |
| api-v3 / ddp-sync / ddp-broker-py / ddp-agents | `66bde0cc...` / `3b9c57f4...` / not in the image / not in the image | unchanged; **ddp-sync, api-v3 and the brokers are not part of this image** |
Held and **not** in it: core #211/#212/#213, scrapers #362 (West Virginia motion rules), ddp-open-states #541 (Oregon), the manifest drafts.

## What the image changes for LIVE states
**Nothing.** It carries Alaska's journal-voter reader (#383, Alaska not live), Delaware's streaming (#384, Delaware not live), and the three key secrets on `ddp-scrapers` for Indiana, New York and DC (none live). Pennsylvania's #380 is already in v108/v109 (its first nightly on it is at 04:00 UTC 12-01).

## The families the run registers, and the THREE rollbacks
The run registers new revisions of **three families**: `ddp-scrapers` (with the three key secrets), `ddp-scrapers-db` (no change except the image tag) and `ddp-scrapers-ca` (copied from the new `ddp-scrapers`, so it lists the same secrets; no database login). **Rollback = deregister all three new revisions** (the script prints the commands): the previous latest (111, 38 and 1) become latest again, and no secrets entry for these keys remains; plus, if step 2 should be undone, the `delete-role-policy` line of `9ca0312`. Ramon's step; you report, never run.

## Does it need another pin cycle? No
Core is unchanged (`034a1d5c`); ddp-sync, EC2 api-v3 and the Mac api-v3 stay as they are. (ddp-sync's own scrapers copy matters only before the first load of KS/SD/OH/SC/IN: own request later.)

## What runs after it (the Mac starts probes; you read)
Indiana, New York and DC probes (the key is the only change; each after a dry run, one per state), a Delaware probe (the closing check of #384: first objects appear within minutes; with `--record-responses`), an Alaska probe for the journal reader (Ramon's scope is already given for those pages), and the 100-bill Ohio and South Carolina probes for gate E.

## Not authorized
Any build, registration, rebuild, restart, IAM change or rollback by you; any scrape, trigger, rescrape, relabel, recompute or archive; any probe launch; any key value anywhere; any write to the broker.

## What I did not verify
That nothing else merges before the run; the three key fields' presence (step 1 of `9ca0312` tells); that the script accepts three secrets at once (it validates each name and one ARN or `ARN:json-key::` per name; I have not run it); the printed build values.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
