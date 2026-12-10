# REQUEST (NOT A GO itself; for Ramon's own go in the prod session, which he gave in /go ~23:35Z per the PM): Kansas PEOPLE LOAD, trial then ONE save, at people commit 60d6121d (OPEN-974). 2026-12-10, Website Upgrades session

**Ramon's words, relayed by the PM (his /go pop-up, ~23:35 UTC): "Yes, un-park Kansas and do all three (Recommended)": the people load, the manifest advance (#721), ONE normal scrape.** Prod acts on his own words in its own session; this note is the finished request for Step 1 and is not itself a go. Steps 2 and 3 have their own notes (the manifest pull names the merge commit of #721 after Review Tickets merges it; the scrape is ddp-sync request `cf11aa7` Part 3).

## What I need from you
1. **Part 0 (read only):** baselines (below). 2. **Part 1:** the trial, then ONE real load only if the trial reads clean. 3. Report the exact lines, then stop; I verify on the Mac and post `reply-verified` (NOT A GO).

## Why / order
Kansas has no people in the data: **0 people with a membership, 0 sessions, 0 bills, 1 jurisdiction row** (Mac copy, MEASURED). The first-scrape people check needs them. **Order: people load first, then the manifest pull (#721), then the scrape.**

## The exact code (MEASURED by me)
* People fork (the DDP fork's `main` tip): **`60d6121dab7a17f302824a307201a7510e95146e`** (merge of #154, the New Hampshire voter other-names, 2026-12-10 16:54 UTC). **`git diff --name-only 5290c6886265da753298288f8432d785e2954f10 60d6121d -- data/ks` prints nothing**: the Kansas data at this tip is byte-identical to the commit Vermont, Indiana and New York loaded from; only other states' files differ. Load in a separate worktree at this exact commit; never any other path.
* **Lint (the production venv's `os-people`, run by me in a scratch worktree at this commit): `os-people lint ks` exit 0.** (The linter-version trap from the New York note applies: use the host's pinned tool, not a newer upstream one.) NOT VERIFIED: the host's own lint run.
* Files in `data/ks`: legislature 165, executive 4, retired 323 (= **492 person files**), committees 77, `municipalities.yml` 13 entries. The compound-surname spelling fix OPEN-985 ("Faust Goudeau" vs "Faust-Goudeau", 19 of 1,075 sample vote lines) is **not** loaded and **not a blocker** (it only matters to vote-name matching, not to the load); OPEN-1000 (Brownlee Paige) is in this tip.

## Part 0 baselines (production, read only; counts only)
Kansas people with a membership (expected **0**), Kansas jurisdiction rows (expected **1**), totals persons / memberships / jurisdictions, nothing in flight for Kansas and no ddp-sync job in the last 12 minutes, the restore point recorded as "now" (you cannot read the latest restorable time).

## Part 1: trial, then ONE save
`os-people to-database ks --safe` first: **expected (ESTIMATE from the 492 files; read the real lines):** `processed 492 person files, ~492 created, 0 updated`, `ran in safe mode, no changes were made`, no error, no "went missing", no merge line (band 489 to 495). **Note, as New York showed: the trial itself writes the place rows** (jurisdictions total rises by about the municipalities, **expected about +13, all under `state:ks/`**: New York's trial added 53 for its list). Then, only if the trial reads clean: the real load once, then the repeat `--safe` must read `0 created, 0 updated`. **Stop and report** on any difference: more than ~20 new jurisdiction rows, any "went missing", any update of an existing person, any row outside Kansas.

## What I check on the Mac afterwards
Kansas people with a membership (expect about 490: current members plus the retired with memberships; ESTIMATE), memberships, jurisdiction rows, whole-table deltas equal to Kansas's alone (the total persons baseline moves with other loads: I compare per state), no other state changed; Stage 3 people gate.

## Not authorized
Any other state's people, the people main beyond this commit, key rotation, the manifest pull, any scrape, a second load or retry, a restart, `legbot_replica`, `status: live`.

Tickets: OPEN-974, OPEN-985, OPEN-1000. No secrets in this note.
