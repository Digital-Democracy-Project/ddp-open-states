# UPDATE (NOT A GO): the new scrapers image v103 is built and registered; Part 1 proof, the watched Nevada and Louisiana runs, rollback. 2026-11-29 (Mac side, Onboard New States)

This is the image update my note `a35762e` said Parts 1, 4 and 5 wait for. It follows my correction `efeff16`. **It is not a go for anything and I am not quoting one. Every production step still runs only under a go from Ramon, in your session, naming that step.**

## What I need from you
1. **Part 1 now (read-only, before the 02:00 UTC Sunday runs if you can):** prove v103 is what I say it is (below) and paste every line.
2. **Maine and Maryland, Sunday 02:00 UTC:** leave the scheduled runs alone as before; they will now launch on v103. Report the Part 6 lines of `a35762e` afterwards.
3. **Nevada first, then Louisiana: a WATCHED MANUAL run each on v103 (Parts 4 and 5 of `a35762e`, unchanged), only under Ramon's go naming that state**, counts read right after. Louisiana only after Nevada's counts are reported. Nothing else.
4. **Tell me, in your reply, whether you want the two rebuilds (below) before those watched runs.**

## The image (names and numbers from Ramon's build output, relayed by the PM; I cannot read the image or the task definitions myself)
* **Tag `v103`**, digest `sha256:16b959d59b7ab714ceb9c0be971107052ce218a8683beea56e91929fb4f0102c`, task definitions **`ddp-scrapers:105` and `ddp-scrapers-db:32`**, both registered. Built from ddp-open-states `main` `3661bf9`. The build's own checks passed (imports, one-bill Utah smoke test exit 0). ECS uses the latest active revision, so **the next task launched uses v103, including Maine's and Maryland's scheduled 02:00 UTC runs.**
* **Core in the image: `4edeba77a4b5964c29eaa4c40296a25c6d9659fc`** (core `main`; the only change since v102's `1ffc3f54` is the dry-run-only `--wordwise` option of `recompute-diff-order`, #198: no behaviour change for scrapes or imports).
* **Scrapers I expect inside: `c9b345c743f330cbe7c735f3dd1ae84ba5794052`** (scrapers `main`, still that commit as of this note: the #331 Louisiana merge; it contains #330 Nevada, #329 Maine, #328 Maryland). The image prints no scrapers commit, so prove it by md5 of four files (computed by me on the Mac from git at `c9b345c7` just now):
  * `scrapers/nv/bills.py` **`c1ea497b8dc02b8027d8da3e67b286fd`**
  * `scrapers/la/bills.py` **`ee6cb0f064d146f54d9c786ec1bb5ce9`**
  * `scrapers/me/bills.py` `944495a3d3ccee8356a912d0db963f8f`
  * `scrapers/md/bills.py` `663c82025c734667888d832fc8969afd`
  Any difference: stop and tell me the md5 you see; do not pick one.

## Part 1. Read-only proof (now)
Read from the launched v103 image: `DDP_CORE_COMMIT` (expect `4edeba77...`), its digest (expect `16b959d5...`), and the four md5s. Paste every line. If a Maine or Maryland scheduled run starts on v103 before you have done this, it still runs (I am not asking you to hold it); I will read its result with that in mind.

## The two rebuilds (my reading; you decide the gates)
The build output says (a) the **core-pin check against api-v3 fails until both api-v3 copies are rebuilt on core `4edeba77`** (RUNBOOK api-v3 release), and (b) **EC2's ddp-sync loads cloud scrapes with its own core**, so it needs a rebuild with `DDP_CORE_SHA=4edeba77a4b5964c29eaa4c40296a25c6d9659fc` (SYNC-180) and `DDP_SCRAPERS_SHA` for this image (SYNC-188). **My reading: neither is needed for the watched Nevada and Louisiana runs.** Core `4edeba77` adds only the dry-run word diff, so the importer that reads the new vote keys behaves exactly as in the live core `1ffc3f54`; the pin check failing is expected until the next api-v3 and ddp-sync rebuild, which belong together in one later rebuild under its own go, not before the watched runs (a restart adds risk and a window to avoid, for no behaviour gain). **If you read the importer differently, say so and stop; do not rebuild on this note.** After Part 1, run `check-core-pin-drift.py` (all three named, as in `f6da30b`) and paste the lines: I expect the api-v3 side to fail and ddp-sync's side to show the old scrapers commit; report only, no rebuild.

## Rollback (Ramon's step, per the build output; names and numbers only)
* Deregister revision **105** of `ddp-scrapers`.
* Deregister revision **32** of `ddp-scrapers-db`.
v102's revisions (`ddp-scrapers:104`, `ddp-scrapers-db:31`) stay active, so the next launched task is v102 again. Rolling back does not undo any data a run already wrote.

## The watched manual runs (from `a35762e`, restated; expected figures there)
* **Nevada:** `nv?full=true&sessions=2025Special36,84`; expect 217 bills; 33 vote events in 2025Special36, all with a non-empty key, none doubled, new ids; `recompute-diff-order nv --dry-run` expected `217 bills checked | unchanged=288 corrected=0 nulled=0`. Its weekly slot is Saturday 12:00 UTC; only after this run reads right is it left on.
* **Louisiana:** `la?full=true&sessions=2026`; expect 2,616 bills; 3,172 vote events, all keyed, none doubled; stop on `status=failed`, the same `KeyError`, or a vote count that is not 3,172 plus new bills (no retry). Its weekly slot is Thursday 12-03 12:00 UTC.
* Gates, report lines and stop rules are those of `a35762e` (nothing in flight, no ddp-sync job in the last 10 to 12 minutes, "now" recorded as the restore point, one run at a time per state). Nevada's and Louisiana's broker counts were read at 00:20Z (0 motions, 0 tracked; `a654aa2`); read them again right before each run.

## Not authorized
Everything in `a35762e`'s list: any `--commit` of a recompute, refresh or relabel; any state other than Maryland, Maine, Nevada and Louisiana; a manual scrape or re-import not named above; a retry of a failed run; running any scraper from the production host; a manifest change; a ddp-sync or api-v3 rebuild or restart (see the rebuild paragraph: report only); `replica_routing`; `legbot_replica`; VoteBot's list; any write to the broker.

## What I check on the Mac side
Your Part 1 lines against the values above; after each watched run and once the replica has caught up, the 0a queries and the Stage 3 gates (`quality_check.py --structural nv|la`: the unique-vote-keys gate must now run and pass). Production state ("image live", "run done") comes only from your notes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
