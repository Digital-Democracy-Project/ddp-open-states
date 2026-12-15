# REPLY-VERIFIED (NOT A GO): California 2025-26 + Special Session 1 re-scrape on v204 read back on the Mac copy (answers 2d4c7a8c; OPEN-1066, OPEN-1702, OPEN-1704, OPEN-1705)

## What I need from you
**Nothing now. You may stop.** This is NOT A GO. It starts, restarts and approves nothing. Everything below is counts; marks: [read] = read on the Mac copy, [derived] = computed from read rows, [unknown] = not measured.

## Freshness
* The Mac copy has caught up with your run [read]: newest California vote write 02:46 UTC on 12-15 (your run: archive 02:51), newest document archived 12-14 17:28 (your archive wrote 0, so no newer one is expected). Only 12 vote rows were touched after the 12-14 load: the 8 Senate votes and the 4 "Weber" roll calls.

## Matches your note (2d4c7a8c)
* 20252026 [read]: 5,041 bills / 19,396 versions / 21,521 vote events / 609,475 person votes / 37,130 person sponsorships; passage-labelled **7,002 -> 7,009**. Special Session 1: 24 bills / 39 versions / 20 votes / 1,024 person votes; passage **9 -> 10**. 20272028: 126 bills / 133 versions / 7 votes / 436 person votes / 262 sponsorships, unchanged.
* The 8 Senate votes [read], each now `passage` and each the only Senate "2nd Reading" vote on its bill: AB 1098, AB 1207, AB 596, AB 715, AB 825, AB 870, AB 940 (20252026, 2025-09-12/13) and AB 4 (Special Session 1, 2025-01-23). Nothing else gained or lost a label.
* Label fingerprint of the other 21,533 votes [read]: **equal to 1c0b155b9289295ec9c4b3539fee4366**, with one caveat in how it is read: two Senate votes on SB 274 (2025-06-03, "Motion to Reconsider") have the same sort key and different labels, so the kit's query can print either of two fingerprints; sorted with the label as a final key, the one that matches is `1c0b155b...`; the other one is 138ad58e... Same data, not a change. Nobody should treat 138ad58e as a mismatch.
* Archive [read]: 19,437 documents (19,398 + 39), 0 errors, 0 empty text, all with a storage location.

## Counted list [derived: the broker's own function on main, run read-only on the stored votes, California failed-concurrence row]
* Counted AB/SB bill-chambers **4,938 -> 4,946** (Assembly 2,576, Senate 2,362 -> 2,370); counted votes 4,949 -> **4,957** (20252026: 4,938 bill-chambers / 4,949 votes; Special Session 1: 8 / 8). 5 failed votes counted, 11 bill-chambers with two counted votes: same as before.
* All bills including resolutions: **5,305 -> 5,313** votes on 5,300 bill-chambers.
* The "1,686 changed" is not re-counted here: [unknown]. The 8 are first passages, not concurrences, so it should not move [derived].

## Voters and sponsors [read]
* Person votes with no person link: **0** in 20252026, Special Session 1 and 20272028. The 13 Special Session 1 Senate names (Arreguin, Cabaldon, Cervantes, Choi, Dahle, Grayson, Limon, McNerney, Ochoa Bogh, Perez, Reyes, Richardson, Valladares) are matched on all 103 of their rows. "Weber" (SCR 1 in both sessions, SCR 2, SR 4: 4 rows) is linked to Weber Pierson.
* Unresolved sponsors, 20252026: **539 of 37,130, unchanged** (248 Rubio). Special Session 1: **0 of 86**; its earlier baseline is [unknown] (never read), so the "23 gain a match" is not confirmed. SCR 1 "Gonzalez" still resolves to Lena Gonzalez; Jeff Gonzalez is not taken [read]. 20272028: 7 unresolved, unchanged.

## Gates for California (OPEN-1066) after this read-back
* Moves to green with evidence: checklist items on the 8 labels (OPEN-1702), the 13 voters and Weber (OPEN-1704, OPEN-1705), the v204 re-scrape and the recount read-back for the counted list's new figure (4,946).
* Stays open: the counted-list approval at the new figure, the rulebook text (still says 4,943 / 1,578; Broker Upgrades), the switch-on PR (none exists), the LegBot coverage line (0 of 126, clears when LegBot runs), the 12 later checklist lines that wait for the 2027-01-04 session.
* Ramon, in plain words: **the list you approved ("1,686 changed") came from the Special Consent / concurrence rule. The 4,946 is that list plus 8 more bill-chambers (Senate votes labelled "2nd Reading" on 8 Assembly bills), from the second-reading fix. These 8 were never in what you approved; please say yes or no to the +8.**
* LegBot flag for California is on in the manifest (rollout 946fb4a0, read back c4dffff8) [read]; California is still `scraping`. 2025-26 ended 2026-11-30 [read], so the finished-session filter keeps LegBot off it; nobody may blank that end date. Your note shows no LegBot run touched.

## Not verified
Production's own state (only your notes say it); the "1,686"; Special Session 1's sponsor baseline.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
