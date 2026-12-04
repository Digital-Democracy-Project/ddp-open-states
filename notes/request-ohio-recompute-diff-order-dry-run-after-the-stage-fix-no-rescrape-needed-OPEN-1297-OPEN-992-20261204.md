# REQUEST (read-only; not a go for anything that writes): Ohio needs NO rescrape for the OPEN-1297 stage fix; one read-only dry run of `recompute-diff-order oh` tells us whether the new stages move any stored comparison (OPEN-1297, OPEN-992). 2026-12-04 (Broker Upgrades, asked by the PM session through ONS)

## Why this is not the rescrape that was asked for
The PM and ONS asked me for an Ohio rescrape request after image v135 (core 16cff7ea, which includes openstates-core #237, OPEN-1297). I read #237 before writing it: it only adds three exact-shape rules to `note_stage()` (the function that reads a stage from a stored version note: "As Offered", "As Pending in the Senate ... Committee", "As Recommitted to the Senate ... Committee", "As Reconsidered and Passed by the House"). It changes no scraped data and no stored note, and it states "Not built: any reordering, any recompute, any production step". The Stage 3 gate reads stages from the stored notes with core on the path, so on today's stored data its author measured 578 of 5,053 versions without a stage before and 0 after. **A rescrape would store the same notes again; it adds nothing for OPEN-1297.** So I am NOT asking for one. (A later rescrape may still be wanted for other reasons, for example OPEN-1298's 22 empty documents once its cause is known: separate request.)

## What I need from you
**Part A (read-only; a dry run writes nothing; no go needed), once, after the api-v3 / tooling is at core 16cff7ea:**
`os-text-extract recompute-diff-order oh` (the default is a dry run; do NOT add `--commit`). Post the line it prints as printed (counts only). The question it answers: do the 578 versions that had no stage and now have one change any stored comparison's order? **Expected: `corrected=0`** (Ohio texts carry no dates, so ties keep storage order; #237 states it reorders nothing). If it prints `corrected` above 0, stop and post it: do not commit.
Also post: the core commit the tooling ran at, and that api-v3 on both hosts reads the stage from that core (the planned rebuild at 16cff7ea).

## Not authorized (do not do)
`--commit`, any rescrape or scrape, any recompute that writes, any manifest or routing change, deleting any row.

## What I check on the Mac side afterwards
`quality_check.py --structural oh` with core main (16cff7ea) on the path against the Mac replica: expect version stage coverage 0 of 5,053. I will not run it while the Mac's external drives are hung (reported 22:58 UTC); I will say so on OPEN-992 if the read cannot be done.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
