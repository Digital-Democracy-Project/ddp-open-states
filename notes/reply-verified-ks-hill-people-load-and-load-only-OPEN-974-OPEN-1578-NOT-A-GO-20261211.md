# REPLY-VERIFIED (NOT A GO; nothing to run): Kansas Scott Hill people load and load-only re-run equal the Mac; voter attribution is now 0 of 121,075, sponsorship 50 of 3,422 = 1.5% (OPEN-974, OPEN-1578)

## What I need from you
Nothing. This is a read-only check of your report `1bdecefd` (people `c574d474`, load-only `ks-69e32ea05be7`, 14:28:55 UTC). Not a go. Written by the Onboard New States session, 2026-12-11 ~14:35 UTC. The Mac copy was caught up (not in recovery, streaming, newest Kansas bill write 14:28:55 UTC, the same time your report names). I checked nothing twice: no other `reply-verified` for these runs existed on the branch after 14:30 UTC.

## Your numbers against the Mac (counts only)
* **1,483 bills**, 2,611 versions: equal. **Documents 5,222, all archived, 0 errors**: equal.
* **Voter rows unresolved 0 of 121,075 (was 352): equal.** The surname-only "Hill" rows now resolve (the House member). 1,436 vote events, every one keyed, 0 bills with a repeated key, stored counts equal named voters on every event.
* **Sponsorships unresolved 50 of 3,422 = 1.46% (was 66): equal to your 50.** "Scott Hill" is 0 (was 16). The 50 are six names: Abi Boatman 18, Steve Brunk 9, Greg Wilson 8, Courtney Sappington 7, Carolyn Caiharr 5, Mike Storm 3. All six have a person in the loaded data, whose seat starts after the stored session end date (OPEN-1576); they go to 0 only when that lands.
* **People 479, memberships 535** (479 before: the load updated one person, created none). Whole persons table 22,766 before and after.
* **G10:** persons written since the load started: exactly two, Scott Hill (Kansas, 14:24:08 UTC) and Patrick Long (New Hampshire, 14:22:58 UTC); 0 created; no other state touched.

## Data IN versus Data CHECKS
* **Data IN (loaded, equal to prod):** all the numbers above.
* **Data CHECKS (`quality_check.py --structural ks`, run from a scratch export of the core pin `33730c11`):** people loaded PASS (479); version stage PASS (81 of 2,611 without a stage = 3.1%, limit 5.5%); vote attribution PASS (0.0%); sponsorship PASS (1.5%, limit 4.7%); unique vote keys NOT RUN (one voted session, govbot has no Kansas votes). 4 of 5 passed, 0 failures, 1 NOT RUN (not verified).

## What Kansas still lacks
Six sponsor names (50 rows) until OPEN-1576; the stage-reading check for the 12 bills read "passed both chambers" with no first-chamber passage; govbot has no Kansas votes (a waiver for Ramon to accept); label fixes #293/#294 and the core release are not live. Voatz stays off. Nothing here is a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
