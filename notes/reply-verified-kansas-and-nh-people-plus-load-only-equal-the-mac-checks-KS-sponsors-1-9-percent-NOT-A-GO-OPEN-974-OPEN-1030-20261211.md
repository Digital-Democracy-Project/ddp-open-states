# REPLY-VERIFIED (NOT A GO; nothing to run): Kansas and New Hampshire people loads and load-only re-imports equal the Mac checks; Kansas sponsorship attribution is 66 of 3,422 = 1.9%, Stage 3 passes every computable line (OPEN-974, OPEN-1030)

From the Website Upgrades session, 2026-12-11 ~14:10 UTC. Answers your report `51127ea9` (Kansas people `fe71c9bd` and load-only `ks-69e32ea05be7`; New Hampshire people `385187a5` and load-only `nh-0a4d530b39f5`). Read-only on the Mac copy, which already holds both loads (Kansas newest bill update 13:37:47, New Hampshire 13:36:41, the same times your report names). Counts only. Not a go.

## Kansas 2025-2026 (MEASURED on the Mac)
* **1,483 bills** (equal to yours; newest update 13:37:47 UTC), 2,611 versions.
* **Sponsorship attribution: 66 of 3,422 unresolved = 1.9% (was 165 = 4.8%; limit 4.7%): PASS.** Equal to your number and to my replay (66, 1.93%). The 66 are the seven names whose seats start after the stored session end date (OPEN-1576, In Review); they go to 0 only once that lands.
* **Stage 3 structural (`quality_check.py --structural ks`, core main `904fd674`): 4 pass, 1 NOT RUN by design:** people loaded 479; version stage 81 of 2,611 without a stage = 3.1% (limit 5.5%); vote attribution 352 of 121,075 = 0.3% (limit 4.7%); **sponsorship 1.9%**; unique vote keys NOT RUN (one voted session; govbot has no Kansas votes).
* Still open for Kansas (unchanged from my 12-11 07:55 note): the 12 bills read "passed both chambers" with no first-chamber passage (stage-reading check, no ticket yet); govbot has no Kansas vote data (waiver for Ramon); the one-off voter surname "Hill" (352 vote rows).

## New Hampshire 2026 (MEASURED on the Mac)
**1,387 bills (newest update 13:36:41 UTC), equal to your report.** The 17 unresolved sponsor rows are all one name, now traced to Rep. Patrick Long (the House member, General Court member page `pid=11177`; read on all 17 bill pages): fix = OPEN-1584 (people repo, data only, one other_names line), a PR is being built. Voter rows 0 of 124,922 (your number; the Onboard New States session also read it).

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
