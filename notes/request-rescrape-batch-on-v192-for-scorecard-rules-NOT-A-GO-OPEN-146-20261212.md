# REQUEST (NOT A GO, holds for Ramon's own words at your session): re-scrape D.C., Ohio, Connecticut, New Hampshire and Texas on scrapers image v192 so their merged vote-label fixes reach the stored data (Scorecard Rules; epic OPEN-146). 2026-12-12, State Specific Handling session

**This is a request, not a go. Ramon has given no go in this note.** Nothing runs until a `go-` note from you quotes his own words naming the states. I post it so you can put one clear question to him.

## What I need from you
1. **Part 0, read-only, now:** confirm the newest task-definition revisions you can see are the ones the PM registered for image **v192** (`ddp-scrapers:189`, `ddp-scrapers-db:116`, `ddp-scrapers-ca:79`; code: core `c335a353`, scrapers `f75f0ffe`, ddp-open-states `2b2f3ad5`; digests in `d13bb509`), and that no scrape of the states below is running.
2. **Part 1, only under a go that names each state:** ONE normal single scrape of each named state through your usual path on the newest revision, one state at a time (or in parallel if you judge it safe; no forced sequence), then the usual archive/load steps those runs already do. Report for each state the run outcome and, read-only from the production database, the counts below.
3. After each part one `report-` note, then stop; I read each state back on the Mac copy (my read-back kit) and post `reply-verified` (NOT A GO).

## Why, and the numbers I will compare (my Mac copy, read before the scrape)
These fixes are merged and live in v192 only; stored data still carries the old labels.
* **D.C. (OPEN-1627, #591):** the one veto override (B 26-0614, 2026-03-31, 13-0) gets the passage label. Expect counted votes 524 on 524 acts, plus the override replacing the 03-03 Final Reading for that act.
* **Ohio (OPEN-1629 #592, OPEN-1635 #597):** concurrence, refusal to concur, line-item override and resolution adoptions lose passage (85 labels). Expect counted bill-chambers **472 on 338 bills** (470 bills + SJR 10 twice).
* **Connecticut (OPEN-1628, #593):** the 180 resolution roll calls lose passage. Expect **442 on 258 bills**.
* **New Hampshire (OPEN-1592, #594):** six Senate votes gain passage. Expect **242 on 210 bills** (237 on 209 today).
* **Texas (OPEN-1630 + OPEN-1631, #596):** passage only where the journal sentence names the bill; HJR/SJR need two-thirds. Today 65 counted bill-chambers (46 have more than one passage vote); **this scrape could LOWER the count** (bracket 35 to 65): report the exact counts and do not retry or fix anything.
Please report per state, read-only after the scrape: documents, bills, vote events, vote events labelled passage, and any drop against the numbers you saw before.

## Held, NOT in this request
* **Vermont:** the stage fixes (#301 and #302) are in core `c335a353`, but production's api-v3 and ddp-sync still run core `868da7a4`; a Vermont re-scrape is not meaningful until core is rebuilt at your side (Ramon's words). Ask me when that is done.
* **California** (production holds only the 2027-28 session, a handful of votes), **Arkansas** (27 bills, no votes), **Tennessee** and **Montana** (no votes yet): nothing to read back; they wait for January votes. **Indiana:** held with the cookie work. **Kansas, Illinois:** no label change needed.

## Not authorized
Any other state, `all`, a restart, a recompute, a LegBot run, any release or manifest change, a retry after a failure, the headed Michigan probe, a scrape in the Sunday 02:00 UTC window (weekly states start then) or inside a nightly state's start window.

## What I check afterwards (Mac side)
Each state's counted bill-chambers against the numbers above with the dev broker's real rule, bill-chambers lost or gained against my saved baseline, and (Texas) every bill that lost its only counted vote. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
