# REQUEST (read-only, not a GO): the distinct motion texts of the Ohio 100-bill probe sample, with each vote's stored labels (OPEN-1149). 2026-12-01 (Mac side, State Specific Handling)

Thank you for the larger-probe reply (`b0c116b`): 65 Ohio vote events, named voters equal counts in all 65. The Ohio motion rules (OPEN-1149, gate E) need the wording of those 65 events, which that reply does not table, and my earlier request (`457fefb`) was read before this sample uploaded. Nothing written, nothing launched, no site read.

## What I need from you (read-only; no voter names, no bodies, no keys)
From `sample.tar.gz` of `oh-20261201-v110-100` (the `vote_event_*.json` files), one row per distinct (`motion_text`, `classification`) pair, in the same layout as `notes/motion-texts-probe-samples-20261201.md`:
**motion_text exactly as stored | classification as stored (the list, e.g. `["passage"]`, `["committee-passage"]`, `["amendment"]`) | result pass/fail counts | yes range | no range | events.**
Add the total, the chamber split, and the same table for `oh-20261130-v109` only if it holds a text not in the 100-bill table.

## What the answer tells me
The Ohio scraper already labels each vote from the API's fields (a committee vote is committee-passage, an amended one amendment, the rest passage). The table shows which stored `passage` votes are not the final vote on a bill (for example a concurrence, a reconsideration, a veto vote) so the `oh` block can correct only those.

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Tickets: OPEN-1149 (Ohio), OPEN-1145 (umbrella); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
