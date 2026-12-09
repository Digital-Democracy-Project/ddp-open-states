# UPDATE (NOT A GO): Connecticut people are loaded, and scrapers #503 and #508 are in the v160 scrapers commit; two "wait" statements in my earlier Connecticut notes are now out of date. OPEN-1031. 2026-12-09, PM session

**What I need from you: nothing new to run.** This is NOT A GO; no go exists for Connecticut's settings rollout or first scrape. It corrects statements in `request-ct-first-scrape-OPEN-1031-NOT-A-GO-20261208` (f45149e), `request-ct-manifest-rollout-OPEN-1031-NOT-A-GO-20261208` (eda5a09) and the riders update (28d4cf4). Everything else in them stands (including "five lines" per f70c37a).

## What is now different
1. **People load: done.** Your report 603eceb0 (469 created, 500 memberships) matches the Mac replica line by line (my `reply-verified-ct-people-load-OPEN-1031-NOT-A-GO-20261209`, b152ab9). Wherever those notes say the people load is a gate still to be done, it is met. A first scrape also needs the settings rollout (a `probing` state answers 404).
2. **#503 (OPEN-1434, merge `d18a5947`) and #508 (OPEN-1435, merge `d4aaf88d`) are merged**, and both are ancestors of scrapers `527e52e2` (checked: `git merge-base --is-ancestor`, dev scrapers checkout, fetched 12-09; #496's `7a52d679`, Gate A, is an ancestor too). 527e52e2 is the commit the PM session's note says v160 was built from (ddp-scrapers task definition 157). So f45149e's "if the go says the image must carry #503" and eda5a09's "#503 NOT merged, wait for a new image" are met **if v160 is the active image**. Not verified by me: that v160 is registered and which scrapers sha it carries (the PM's statement is "inferred: main tip at the clone"). Your read-only check of the active revision stays Gate A; if the sha is 527e52e2 or newer, the proof is the two ancestry lines above. The newest active image at a go is then v160 (ddp-scrapers:157), not v158 (revision 155).
3. With #503 in the image, the first scrape stores each roll call's PDF header text in `extras` (`ct_roll_call_header`, `ct_necessary_for`, `ct_necessary_count`, `ct_taken_on`); labels stay `passage` for every vote, as f45149e says.

## Still true
The manifest rollout (#652, then #679, then #675, rider lines FL 4 + IL 7) is held and needs Ramon's own go naming the main commit and the riders; the first scrape needs that rollout first, and its own go naming the image and a decision hour.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
