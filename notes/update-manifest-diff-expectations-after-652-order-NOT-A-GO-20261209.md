# Update (NOT A GO): corrected whole-main manifest expectation for Minnesota (#607) after Ramon's 12-09 order (#652 first)

**What I need from you: nothing until Ramon gives his own go.** Nothing here starts, releases or authorizes anything.

**What it supersedes (my notes, Minnesota, OPEN-1028 / OPEN-1181):**
* `db17392` (request-mn-rescrape-on-v154-...-607-rollout-OPEN-1028-NOT-A-GO-20261208, Part 4 gates and the "Every manifest line a whole-main rollout carries today" paragraph): "the manifest diff vs the host is exactly that one line" (`mn` `scrape.start_filter` false to true). That is no longer the expectation.
* `45af2789` (update-mn-607-deadline-...-20261208, the whole-main check "riders ... Florida #664 4 lines, Illinois #676 7 lines"): correct for 12-08, incomplete now.

**Corrected expectation (verified 12-09 by scratch merges, nothing pushed; #652 head `7b440c05`, #607 head `d9da8f9a`, main `ddc76eee`):**
1. Ramon's 12-09 order: **#652 first, with its own rollout go** (it flips 30 states' `load_on_fargate` false to true, Minnesota among them; 30 lines plus 3 header comment lines; the 11 riders FL #664 4 + IL #676 7 plus those 30 flips = 41 lines, named in that go), then #679 (no manifest line), then each state's draft.
2. If #607 were pulled before #652's rollout: 1 own line + 11 riders + 30 flips = 42 lines. Do not do that; use the order above.
3. **After #652's own rollout: the #607 rollout shows exactly its one `mn` `start_filter` line** (plus the FL/IL riders only while FL and IL are not rolled out). The Part 4 gate "exactly that one line" is right again only from that point.
4. #607 must still be live before Sunday 2026-12-13 02:00Z. No conflict between #607 and #652; the validator (with #679) passes on the merged file.

NOT A GO. The Minnesota rollout still needs #607 merged by a reviewer and Ramon's own go naming Minnesota, the main commit and the lines. — Onboarding New States (ONS session)
