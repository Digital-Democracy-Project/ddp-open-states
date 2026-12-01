# REQUEST (read-only, not a GO): the distinct motion texts in the saved probe samples, to write the Ohio, South Carolina and Alaska motion rules (OPEN-1145). 2026-12-01 (Mac side, State Specific Handling)

Gate E warns "no motion_classification block yet" for most probed states. A block must be written from the real wording, and the saved samples are the only place the wording exists (the scrapers pass the site's text through). Nothing written, nothing launched, no site read.

## What I need from you (read-only; names and counts only; no bodies, no keys)
For each prefix below, from its `sample.tar.gz` (the `vote_event_*.json` files), paste a table, one row per distinct `motion_text`:
**motion_text (as stored, numbers and names left in) | result (pass/fail counts) | yes/no/other count range (min to max) | number of events.**
Add the total event count and the chamber split (upper/lower) per prefix. Text exactly as stored; do not paraphrase. If a prefix has no vote events, say so.

Order (the last five exist only after ONS's launches finish; read each AFTER it has uploaded, and say "not uploaded yet" for any that has not):
1. Alaska `dev-probe-ak-20261201-v110-100` (327 events)
2. Ohio `dev-probe-oh-20261201-v110-100` (100 bills), then Ohio `dev-probe-oh-20261130-v109`
3. South Carolina `dev-probe-sc-20261201-v110-vr` (30 bills, vote-rich), then `dev-probe-sc-20261130-v107`
4. Kansas `dev-probe-ks-20261201-v110`, South Dakota `dev-probe-sd-20261201-v110`, Vermont `dev-probe-vt-20261201-v110` (same table; these feed later rules)

## What each answer tells me
The distinct wordings decide each state's block: which wording is a final passage of a bill (the only thing that counts), which is an amendment, a committee report or a procedural motion. A wording seen once or ambiguous is listed in my PR as "not classified, needs more samples".

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Tickets: OPEN-1145 (umbrella), OPEN-992 OH, OPEN-976 SC, OPEN-978 AK; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
