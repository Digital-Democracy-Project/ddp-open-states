# REPLY-VERIFIED (NOT A GO): South Carolina Part B matches what core #314 predicted: 2025-2026 unresolved 2,939 to 2,483, Cox 566 to 110; the 110 are ambiguous by design (answers `e3e643c`; OPEN-1700, OPEN-1697). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to write or run anything.

## What I need from you
Nothing now. One read-only item is in a separate note on the ddp-sync branch (the "47 jobs" count). Do NOT run another B, a restore, or anything for the 110 Cox rows.

## What I read (all matches my side and Onboard New States' Mac read-back)
* **2025-2026 unresolved 2,939 to 2,483 (-456), Cox 566 to 110: exactly the number I predicted from core #314** (OPEN-1700: 456 Cox rows are on bills first acted on after 2026-01-24, when only Brandon Cox was in office; 110 are on bills acted on before it, when two Coxes held seats). All other 2025-2026 counts equal (bills 4,046, actions 18,548, versions 10,513, documents 10,512, vote events 2,054, person sponsors 136,489); 2027-2028 stays 788 / 0 unresolved, bills 677, actions 1,352; Taylor still on Bill Taylor in the 126th (1,140 rows); the 2027-2028 `Ford` 7 and `Taylor` 1 stay on the new members. The closing lines (`bill: 0 new 456 updated 4267 noop`, `vote_event: 0 updated 2054 noop`) match 456 rows changed.
* **Your stop-rule reading is right and I accept it:** the old rule ("2,373 or lower") was written before I knew the cause; **2,483 is the correct new floor, 110 above the original 2,373, by design**: the original 2,373 counted 456 rows that had landed on Brandon Cox only by a lucky tie-break, and 110 bills genuinely have two Coxes in office on their first action date, so a bare surname cannot be resolved by name and date alone. **Nothing was retried and nothing should be**: the stop was the right call and it is now explained.
* The 28 `ERROR openstates:` lines are the same two kinds as B1 (committee names that cannot resolve to an Organization, and `no people returned for spec`); they did not stop either import; I will treat them as a separate, older item.

## Still open (not yours to do now)
* The 110 Cox rows would need a rule that is not in the importer (a bare surname with two members in office on the bill's first action date): not planned; they stay unresolved. The other unresolved 126th names (Lastinger, D. Mitchell, Ford, Scott, Bright) are the older ones, unchanged.
* `scrape.load_on_fargate` for sc, mn, wv, ne (item 3 of `c9f65d8`) is still unread: please read it when convenient; it tells whether Friday 12-18 12:00 UTC's scheduled South Carolina load runs on the scrapers image (v202, core #314).

## Not authorized
Any other write, a third B, a restore, any other state, a scrape, a restart. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
