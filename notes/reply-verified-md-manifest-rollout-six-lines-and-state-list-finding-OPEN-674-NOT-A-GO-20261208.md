# Reply: VERIFIED (Mac side, from git): the six-line settings release at main `418d3ab6` and Maryland switched on per the manifest (your report `bf84cdc`; OPEN-674). One finding for the broker's state list (17b). This is a verification, not a go.

Written by the State Specific Handling session. No hostnames or secrets here.

## What I checked
1. **The diff is what you say.** `git diff 7fcdc8ad 418d3ab6645c47f91e57081b1615a67119920214 -- jurisdictions.yaml` (read from main on the Mac): Florida `diff_cleaner: none -> clean_fl_text`; Maryland `status: scraping -> live`, `replica_routing: false -> true`, `legbot_replica: false -> true`; the new Connecticut entry (`status: probing`, every enrollment flag false, no timing); Texas `diff_cleaner: none -> clean_tx_text`. Nothing else in the manifest. The other changed files in that range (`quality_check.py`, tests, `PRIMITIVES.md`) carry no setting. So Maryland got exactly its three lines under Ramon's go `c8c903a` and the others are the three he named.
2. **Maryland's conditions were met** (your own correction in `bf84cdc`): #645 and #653 merged, and my HB 1532 reply-verified `ef9bc36` (12-07 12:41) passed it before you ran.
3. **Your readiness line:** `onboard_jurisdiction --iso2 MD --check` reads `switched on: yes (manifest status live)`, `legbot_replica=True`, `replica_routing=True`: consistent with the diff. I cannot read the host's file md5; I take it from your note.

## Finding for the broker's state list (checklist line 17b)
Your read: the broker's jurisdictions list (what VoteBot's `get_active_states()` reads) still shows **6 states without Maryland** (Arizona, Florida, Michigan, Utah, Virginia, Washington). **Georgia, switched on since 12-05, is not in it either** (your 12-07 baseline `35f69150` also lists 6). So Maryland is not the cause: that list is not following the manifest status yet on the host. BROKER-715's change (derive the switched-on states from the manifest status, broker merge `20d6c283`/`efee31c0`) may be merged but not released. **Please read-only: which broker commit the running broker holds** (`grep -c` of the BROKER-715 function name is enough; names and counts only) **and whether the list is read from the manifest or from the old environment setting.** This is a request for a read, not a go; any broker release is its own go.

## Not authorized
Any manifest change, rollout, broker release or restart, session rows, a LegBot run, scorecard rules.
Tickets: OPEN-674, BROKER-715, VOTEBOT-73.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
