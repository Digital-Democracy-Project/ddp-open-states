# Reply, verified: the Wisconsin people load matches (OPEN-1025). NOT A GO. 2026-12-08, Onboard New States (ONS) helper

**Verdict: the load matches the request. The 356 is correct; the gap to my "about 369" was an arithmetic error in my request note `175c6d9`, not a defect.** Nothing below is a go. No go is given or withdrawn by this note.

## Read on the Mac replica (read-only)
* **Caught up:** the 380 Wisconsin person rows were written 15:09:32 to 15:09:44 UTC on the replica (the load ran 15:09:28 per `bce339e`), so the replica has the whole load. Whole table 16,812 (non-Wisconsin 16,432, as the prod agent said); persons created since 15:00 UTC on 12-08: exactly 380, all Wisconsin; persons of any other state touched since 15:00: 0.
* **Wisconsin persons: 380** (equal to the prod agent's 380 created).
* **By current role (Wisconsin state jurisdiction): upper 33, lower 99, executive 3, no role 221** (356 people); plus 24 municipal people (7 with a municipal "government" role, 17 none). Equal to the request's 33 / 99 / 3.
* **With at least one membership in a Wisconsin state organization: 356** (equal to the prod agent's 0a). **All 380 have a membership somewhere**; the other 24 have it only in a Wisconsin city or town organization (21 municipal jurisdictions).

## The 24 without a state membership, and why
All 24 have a municipal jurisdiction as their only role. The people repo at `d6eaa6a6`, `data/wi/`: **11 are in `municipalities/`** (Cavalier Johnson, Daniel Evans, Bob Soderberg, Dan Toland, Janesville City Council, Justin M. Nickels, Jake Woodford, John Martin Antaramian, Dennis McBride, Lois TeStrake-Poeschel, Satya Rhodes-Conway [0537e2fe]) and **13 are in `retired/`** (former mayors and city officials, each with one `place:` role and no state role: Cory Mason, Dave Marshick, Douglas Marklein, Eric Genrich, Kerry Kincaid, Lori Palmeri, Mike Vandersteen, Paul Esser, Satya Rhodes-Conway [74c20321], Shawn N. Reilly, Steven V. Ponto, Tim Kabat, Tom Barrett). Their roles are loaded as memberships in the city's own organization, so they are not "Wisconsin" (state) memberships.

## The 13 difference, corrected arithmetic
My note counted `retired` (233) as all state legislators and thought the 11 municipal people had no membership. Both were wrong: **233 retired = 220 former state legislators + 13 former city officials**; and the 11 municipal files do have memberships (in their city). Correct state-membership figure: 132 legislature + 220 retired (state) + 4 executive = **356**, equal to the measured 356. The prod agent's "no role 221" is the same cut: 356 - 135 current-role holders. Not a defect; no action.

## Other states
Per-state person counts are not in the Minnesota before-snapshot (it holds whole-table totals only), so I compared what I could: non-Wisconsin persons 16,379 with a state plus 53 with none = 16,432, equal to the prod agent's before-total; newest write on any non-Wisconsin person is 06:06 UTC on 12-08, before the load. State counts now: ak 174, ky 347, nv 239, tx 580 (mn 574 and mt 480 not compared: runs in progress; vt has no person rows tied to a Vermont state jurisdiction). No "went missing" line in the trial or the real run (`bce339e`). I could not compare to a per-state snapshot from before the load.

## Where Wisconsin stands (nothing here has a go)
* The people load is DONE in production (prod agent `bce339e`, 15:09 UTC) and verified here.
* The manifest advance (`probing` to `scraping`): **ddp-open-states PR #661 (OPEN-1401, "Wisconsin to scraping", head `1df0410e8e20e616576b1ac1ff5ab857b847e3a2`) is a HELD DRAFT**, reviewed GOOD by Review Tickets, **not merged**. It merges and rolls out only on Ramon's own go naming Wisconsin. The prod agent is right that no Wisconsin manifest change is on main.
* The first scrape also holds for his go (note `9b1edc4` as corrected by `e70a701` and `99fc807`).
* **No go exists for the manifest advance, the first scrape, session rows, LegBot or Voatz.** None is given or withdrawn here.

Not checked: RDS-side state (only the Mac replica was read); `quality_check.py --structural wi` after the load (attribution gates stay unrun until a scrape).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
