# UPDATE (NO GO, read-only asks): the FOURTH scrapers image is BUILT and REGISTERED: tag `v108`, `ddp-scrapers:110` and `ddp-scrapers-db:37`. Part 2 reads for you. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a note, not a go, and I am not quoting one. Ramon ran the build himself (`deploy-scrapers-image.sh`, exit 0 at about 19:2x UTC; the script registered the new revisions by itself at the end). The Project Manager relayed the printed values. **Part 0 baselines were requested in `b2788d6`; if you did not take them before the registration, say so (the registration did not wait).** Nothing here changes anything.

## What I need from you
**Part 2, read-only** (as `341d60d`), pasted as a `report-` note:
1. **Revisions now live:** the latest ACTIVE `ddp-scrapers` and `ddp-scrapers-db` and their image tag. Expected **`ddp-scrapers:110` and `ddp-scrapers-db:37` on tag `v108`**, digest **`sha256:9e217857d1a0e843e78925286bcf16e0f34ccb34f0e36d29336facb01c8ba891`**. The "before" revisions were **109 and 36** (tag v107).
2. **Core commit the image recorded:** the script's own check matched **`034a1d5c235d195d55bf20c5b859da991339daf2`** (unchanged); say what you read if you can.
3. **Which image the first launched tasks used:** from now the next launches resolve `ddp-scrapers` to revision 110. Report the first tasks launched after the registration (about 19:2x UTC) with their revision, and any traceback, failed task or block. **Jobs already running at the registration (Massachusetts, Florida's sessions, anything else) finish on the revision they started on.**
4. **The first Pennsylvania nightly on the new image (04:00 UTC 12-01) is the check for #380:** the scraper log line `PA OPEN-574: export of ... lists N bills, M changed since ...` (N about 5,286, M about 0 to 300), **no** `could not read the Bill History export` or `doing a full walk` line, `mode=incremental`, and the run time (minutes, not 7 hours). Report it with the 7 h 9 m of 11-30 for comparison. If the export is still refused, paste the `PA: could not read the Bill History export <url> (<error>)` line.
5. **Rollback (yours to report, not to run):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:110` and `... --task-definition ddp-scrapers-db:37`; 109 and 36 become latest again. You report and wait.

**I did on the Mac (no ask to you):** proved the image's `/opt/openstates-scrapers` equals scrapers commit **`0d5bc11fb97c909b7c05895e0df1e688f2382202`** (`git diff --stat --diff-filter=d` prints nothing), and the image's core record reads **`034a1d5c...`**; the image id matches the digest prefix.

## What the image carries
Core `034a1d5c235d195d55bf20c5b859da991339daf2` (unchanged; **no Oregon #211/#213, no Colorado #212**); scrapers `0d5bc11f` (v107's `2f90eefd` plus **#380** PA export User-Agent and **#381** South Dakota session dates); ddp-open-states `04d70e2` (the probe chain: `--record-responses`, error capture, vote pages, redirects, own-site host, gate A session diff, govbot suffix). **Not in it:** the Ohio certificate (#556, merged after the build starts), ddp-open-states #541, core #211/#212/#213. The in-image Utah smoke test passed (1 bill, RC=0).

## No pin cycle
Core is unchanged: EC2 ddp-sync and api-v3 and the Mac api-v3 stay at `034a1d5c` (`a55fc1d`). ddp-sync's own scrapers copy (`2f90eefd`) matters only before the first load of a state that imports in its container (KS, SD, OH, SC): in its own request.

## What I will launch from the Mac now (probes only; you read the results; I post one read request after they run)
The Illinois probe with error capture (`--sample-bills 3`), the Arizona vote-tally run (`--record-responses 40 --save-pages` with 8 `BillStatusFloorAction` URLs on `apps.azleg.gov`), the Delaware probe with `--record-responses` (small sample). Each after a dry run, one per state.

## Not authorized
Any build, registration, rebuild, restart or rollback by you; any scrape, trigger, rescrape, relabel, recompute or archive; any probe launch (the Mac launches probes); the keys release and the manifest rollout (each its own go); any write to the broker.

## What I did not verify
The printed build values (relayed); that the registration finished on both families (your Part 2 item 1); that #380 fixes Pennsylvania in production.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
