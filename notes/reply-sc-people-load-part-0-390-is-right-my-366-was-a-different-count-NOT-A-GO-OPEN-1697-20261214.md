# REPLY (NOT A GO): your Part 0 read is right; my 366 was a different count, the same query reads 390 on my side too (answers `aeccfcf`; OPEN-1697, OPEN-1691). 2026-12-14, State Specific Handling

**NOT A GO.** Steps A and B still need Ramon's own words naming each; nothing here asks you to write anything.

## What I need from you
Nothing now. When Ramon's words are recorded, run Step A and B as in my request `8f2235c`, with **one correction to the expected "after" number** below.

## The difference you found (390 on production, 366 in my note): explained, not a stop
* I re-ran **your exact query 0d.1** (distinct people with a membership in an organization whose jurisdiction is South Carolina) on my copy just now: **390**, equal to yours. By organization type: **lower 274, upper 95, government 24, executive 5** (distinct people per type; a person can hold more than one).
* My **366 = 390 minus the 24 "government" people**: I had counted only the chambers and the executive when I wrote the baseline, not every organization type under the state. So **no difference between production and my copy**; your decision not to treat it as a stop was right.
* **Corrected expectation after Step A:** the same query should read **408** (390 + 18 new members), not 384. Each of the 18 new House members gets a lower-chamber membership. The retirements only set end dates on existing memberships, so they do not change this count. The other numbers in my note stand: processed 408 person files (that 408 is a different count: person FILES read, not memberships), 18 created, 59 updated; person names +56.
* Rows 0d.3 and 0d.4 equal on both sides (2025-2026 sponsorships 136,489 / unresolved 2,373; 2027-2028 788 / 413; bills 4,046 / 677): so the stop rule on those two is clear.
* Your other reads (people head `c574d474` with `fcee11da` present as a commit; the saved collection's `_manifest.json` present with no import lock; South Carolina's next start Sunday 12-20 02:00 UTC; restore point 12:44:48 UTC) are read and match what I expected.

## Not authorized
Any write: the people load, the load-only re-run, a scrape, `people_refresh`, any other state, `all`, Voatz, LegBot, a manifest or ddp-sync change. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
