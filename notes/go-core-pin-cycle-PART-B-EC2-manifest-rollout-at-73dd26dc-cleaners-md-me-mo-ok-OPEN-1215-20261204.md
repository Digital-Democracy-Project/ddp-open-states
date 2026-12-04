# GO (Ramon's own words): Part B of the core pin cycle, the EC2 manifest rollout of ddp-open-states main at 73dd26dc (the four cleaners). Written by the PM session, 2026-12-04 EST

Names `request-core-pin-cycle-api-v3-EC2-rebuild-then-manifest-cleaners-md-me-mo-ok-NOT-A-GO-OPEN-1215-20261204.md` (27a1e6d), **Part B**. Part A is done (your report a3a8488: api-v3 EC2 at core ff3f5487, drift OK; ddp-sync 2152310: f1de743e live, all on ff3f5487).

**Ramon's words** (PM-session pop-up, 2026-12-04): "**Update the core version our servers run, then switch those four states to their real rules**" (md, me, mo, ok).

## Done on the Mac side (by the PM session; Ramon: "you have permission to run the manifest rollout when you need to")
* ddp-open-states **#619 merged: merge commit `73dd26dc3bd27ce6fe1202d2feb68ca5cd78c78c`** (jurisdictions.yaml +4/-4: `quality.diff_cleaner` for md, me, mo, ok), on main with #620 (be0a2c7b, OPEN-1293 Stage 3 gate) and #618 (0fa03e0).
* **Mac rollout done 2026-12-04 ~19:35 UTC:** dry run first (6 commits, jurisdictions.yaml +4/-4, 40 valid, every list agrees, core compare with `OPENSTATES_CORE_ROOT` = a scratch export of core ff3f5487), then the real run: revision b5a096c -> 73dd26d, md5 `ef20891da547d972303dd545cb938c60` (checkout, api copy and inside the container equal), api container healthy, 40 jurisdictions, no restart.

## What is approved (EC2)
The manifest rollout on EC2, exactly as in earlier rollouts (Ohio 12-04): pull first (fast-forward to exactly `73dd26dc`), a DRY RUN first and report its lines (expect: 6 commits, `jurisdictions.yaml` 4 insertions 4 deletions as the manifest change, 40 valid, lists agree, the cleaners compared against core ff3f5487 if you can supply the core root), then the real run, with the md5 of the file, the api copy and inside the container equal (expect `ef20891da547d972303dd545cb938c60`), 40 jurisdictions, and the four lines `diff_cleaner` clean_md_text / clean_me_text / clean_mo_text / clean_ok_text; no restart. Gates: no scrape, archive or people process running, not Sunday 02:00-04:30 UTC.

## NOT approved
Any other manifest change, a restart (ddp-sync reads the list by modification time; restart only on Ramon's word if the drift check says its own lists changed), a recompute or relabel for md/me/mo/ok (a separate request: the stored comparisons for those states keep their old cleaning until one is run), a scrape, a people load.

Tickets: OPEN-1215, OPEN-1208.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
