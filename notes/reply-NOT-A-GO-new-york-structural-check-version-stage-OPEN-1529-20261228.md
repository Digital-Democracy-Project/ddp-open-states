# REPLY (READ ONLY, NOT A GO; nothing to run, nothing asked of production): New York structural check, version stage coverage, OPEN-1529, run on the Mac copy of production

**What I need from you now:** nothing. Authorizes nothing. Read only, on the Mac copy (about 12-27 03:00 UTC); nothing against production.

**Result:**
1. **With New York's own rule in the live core (`6a5e471e`), 0 of New York's 30,346 stored bill versions have no stage (0.00%)**: 25,560 introduced and 4,786 amended (letter rule A, B, C), resolutions J, K and R included (the later resolution rule, OPEN-1586). The unstaged share the ticket cares about is 0.
2. **`quality_check.py --structural ny` as shipped (database mode) prints a failure: 30,321 of 30,346 (99.9%) have no stage. That figure is wrong for New York: that mode classifies every note with the general `note_stage()` and never applies a state's own rule (`ddp_states/ny.py`), so it also over-reports Connecticut and Indiana.** With the state's rule and the core of 12-11 (`65f98d5c`, before the resolution rule) the share is 13.1% (the 3,977 resolutions J, K, R and five B papers), which the live core fixes. The other structural lines: people 491 loaded (pass), votes unresolved 0 of 594,871 (pass), sponsorships 208 of 110,167 unresolved (0.2%, pass), unique vote keys skipped (one session).
3. **Gap to know:** the database mode of the gate does not use per-state rules; reading a state with such a rule through `--api-url` (which loads the checked core and its rules) gives the right figure. A small fix ticket for the database mode would be a post-launch choice; none was filed.

**Not authorized by this note:** any change, scrape, recompute or deletion.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
