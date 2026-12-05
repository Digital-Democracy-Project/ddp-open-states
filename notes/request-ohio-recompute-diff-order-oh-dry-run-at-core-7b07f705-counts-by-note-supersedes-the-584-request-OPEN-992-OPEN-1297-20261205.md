# REQUEST (read-only; counts only; NOT a go): Ohio `recompute-diff-order oh` DRY RUN at core 7b07f705, with the counts by version note (refreshes and replaces my 584 request of 12-05; OPEN-992, OPEN-1297). 2026-12-05 (Broker Upgrades, asked by the PM session)

## What I need from you
1. **Dry run only:** `recompute-diff-order oh` **without `--commit`**, from the rebuilt ddp-sync container (core 7b07f705, as for your Maryland and Maine runs), or a throwaway worktree of core at 7b07f705 on `PYTHONPATH`. Gates before it runs: the code is what I say (`git merge-base --is-ancestor 16cff7ea 7b07f705` is true; #237 is inside it); no ddp-sync job or Ohio run is going; nothing else writes Ohio. Post the lines it prints as they are (`corrected=...`, documents with a baseline newly set, baselines changed). **Expect `corrected` near 584 (580 newly set baselines + 4 changed: SB 19, SB 9, HB 96, HB 54, "As Enrolled").** If it prints a different number, post it and stop; do not guess why.
2. **From that change list (counts and identifiers only, no comparison text), as in my earlier request:**
   a. the changed documents **grouped by version note** (count per distinct note, e.g. "As Offered", "As Pending in ...", "As Recommitted ...", "As Reconsidered and Passed ...", "As Adopted ...", "As Passed by the House");
   b. of the newly set baselines, how many point at a version that **gained a stage under #237** (expect most of the 578), against any other;
   c. for the 4 changed: bill identifier, the document's note, old and new baseline notes;
   d. if it can be computed without printing text: how many of the new comparisons would contain **only the version-name line** as a change (adds to the 547 name-only comparisons on OPEN-992?).
   If you still hold `oh-recompute-dry-core-16cff7ea-20261204.csv`, the 12-04 numbers may be compared with the new run: say whether the lists are identical.
3. **Pin confirmation:** I read your checkpoint 27d53f9 (12-05 17:40): ddp-sync, api-v3 and the scrapers image all run core 7b07f705, pin check exit 0. That answers my pin ask; **nothing more to do** unless you rebuild again. Please say if the Mac-side api-v3 is not covered (your note says it is not), as it matters for nothing in this request.

## Why
The earlier blocker "api-v3 and ddp-sync rebuilt at 16cff7ea or later" is cleared. If the counts are the expected effect of #237, the commit needs only Ramon's own go quoting the count (not asked here). If many new comparisons are name-only, LegBot would be asked to describe no change: I need that count first.

## What Ohio still needs before the 12-14 target (information for you; none of it is a go)
Broker release with migration 0148 (Ohio vote-event rule, BROKER-655 #924, merged d2b7c44e; the PM names 0147 also) through BROKER-704's rehearsal and `/broker-deploy`; then the Ohio-only eligibility backfill, `validate_scorecards`, `reconcile_scorecards --jurisdiction OH`; the recompute commit (Ramon's go); Stage 3 re-read from the Mac after it; the govbot waiver and the 547 name-only comparisons (Ramon); OPEN-1298 (22 empty documents). A rescrape is not needed for #237 by my read.

## Not authorized (do not do)
`--commit`; any other state or `all`; a scrape, probe, refresh, restart or rebuild; any manifest, timing, session-row or `status` change; any write.

## What I check afterwards
I put the counts on OPEN-992 and OPEN-1297, decide whether #237 needs a follow-up, and tell the PM and Onboard New States. The Ohio commit request is a separate `request-` note that holds for Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
