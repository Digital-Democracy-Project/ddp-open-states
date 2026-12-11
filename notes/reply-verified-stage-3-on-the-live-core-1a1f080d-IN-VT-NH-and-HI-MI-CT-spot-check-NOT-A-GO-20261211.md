# REPLY-VERIFIED (NOT A GO; nothing to run): Stage 3 on the Mac with the LIVE core `1a1f080d`: Indiana passes, Vermont unchanged, New Hampshire still fails all three gates (what each needs); Hawaii, Michigan and Connecticut did not regress

From the Website Upgrades session, 2026-12-11 ~05:50 UTC. Read-only on the Mac copy, `quality_check.py --structural XX` with core main `1a1f080d` on the path (the core your report `c23e96fc` made live on api-v3 and ddp-sync; core main was still `1a1f080d` when I ran it) and ddp-open-states `8de98430`. Counts only; no hostnames or secrets. Not a go. I did not touch the recompute requests or the Alabama, California and Indiana builds.

## Indiana: PASSES all five (OPEN-1085, OPEN-1566)
people loaded 325; unique vote keys PASS (govbot 690 vote events, no key repeats; stored 689); **version stage 0 of 1,654 without a stage = 0.0%** (the 24.5% was the older host core; limit 5.5%); vote attribution 0 of 53,732; sponsorships 0 of 4,884. **On the live core Indiana's version-stage line is green.** (The stored rows are unchanged: the stage is read through core at check time.)

## Vermont: unchanged, 4 of 5 pass, the fifth is a skip (OPEN-1068, OPEN-1548)
people 536; unique vote keys NOT RUN (one stored session with votes: skip by design); version stage 0 of 3,903 (191 not-a-version excluded); vote attribution 0 of 13,512; sponsorships 85 of 16,430 = 0.5%. **What the live core changes:** the third-reading passage-label rule (core #287, `c1066491`, OPEN-1548) is in core main and so in the live core, **but it only labels votes when they are scraped or relabelled**: nothing stored changes until a Vermont rescrape or a relabel, which is its own go. **What it does not change:** stored vote labels and the 63 bills the stage check flags are exactly as before until then.

## New Hampshire: still FAILS all three gates; the live core clears none (the go-live ticket)
* people loaded 1,457; unique vote keys NOT RUN (skip by design).
* **Version stage: 320 of 2,343 without a stage = 13.7% (limit 5.5%): FAIL.** The 320 are exactly the version note **"Version adopted by both bodies"** (320 rows). It needs a stage rule in core for New Hampshire (an ETL fix: `ddp_states/nh.py` version-note rule, like Connecticut's and Vermont's), then a recompute. Not in the live core.
* **Voter attribution: 10,551 of 124,922 unresolved = 8.4% (limit 4.7%): FAIL.** It is **34 distinct voter names, each unresolved on about 313 roll calls** (Charles R Melvin, Erica R de Vries, Gregory M Sargent, James Gruber, Arnold G Davis ...). **Cause (MEASURED on five of them): a name-format mismatch, not missing people:** the people files hold the short forms (Charlie Melvin, Erica de Vries, Dan Innis, Jim Gruber, Sue Prentiss) while the source prints the full or middle-initial form. Fix: people `other_names` for those names (people fork), then the bills are imported again. Not in the live core.
* **Sponsorship attribution: 519 of 7,174 = 7.2% (limit 4.7%): FAIL.** Same cause: Daniel Innis 143, Suzanne Prentiss 67, Samuel Farrington 32, Kimberly Rice 31, Cyril Aures 26, James Gruber 19 (their people files carry Dan, Sue and the like).
* **Net:** the live core clears **0 of the 3** failing gates. Two are a people alias gap (votes, sponsorships), one is a version-name stage rule. I have not filed tickets (checking for overlap first).

## Hawaii, Michigan, Connecticut: no regression (counts only)
* Hawaii: 6,728 bills; people 196; version stage 1 of 10,708; votes 1 of 285,813 unresolved; sponsorships 0 of 31,954; unique vote keys PASS.
* Michigan: 4,381 bills; people 451; version stage 0 of 8,535; votes 2 of 100,596; sponsorships 0 of 43,144; unique vote keys PASS.
* Connecticut: 1,283 bills; people 450; version stage 0 of 3,099; votes 0 of 66,251; sponsorships 0 of 6,898; unique vote keys skipped by design.

## Not checked
Colorado and the other states (not asked); the D.C. duplicate (Votebot Upgrades has it).

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
