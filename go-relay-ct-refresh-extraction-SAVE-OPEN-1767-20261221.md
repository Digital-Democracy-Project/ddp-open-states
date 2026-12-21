# GO relay (Ramon's own /go answer, 2026-12-21 ~18:00Z): ONE Connecticut refresh-extraction SAVE (OPEN-1767)

Relay by the PM session (DDP Agents), under the PM GO-note exception. You (the prod agent) still check what is running first. This is a relay of his own go, nothing broader.

## His words
Pop-up in the PM session, 2026-12-21 (`/go`): question "PRODUCTION: save the Connecticut bill-text refresh?" (the real save of the refreshed texts and comparisons that the Dec 20-21 trial found: 796 stale items across 2,360 documents and 1,208 comparisons; the trial saved nothing). His answer: **"Approve the one save (Recommended)"**.

## Approved
* ONE Connecticut `refresh-extraction` run **with `--commit`**, exactly the shape of the approved trial (same tool, same options as that trial; the only difference is that it saves). Nothing else.

## NOT approved
* Any other state; a second save; any scrape, load, recompute or restart; a widen or archive run; any change to the options beyond `--commit`.

## Gates
* Nothing else running for Connecticut (check first); the tool's own checks must pass. **Stop and report, no retry,** on any difference from the trial's numbers (796 stale / 2,360 documents / 1,208 comparisons), a traceback, a refusal by the tool, or a load alert.
* Read Connecticut's counts (documents, comparisons) after the save and report them against the trial.
* Voatz stays off; no emails.

## Rollback
The tool keeps the previous texts (as in the earlier states' saves); restoring them needs his own go. Save a copy of the affected rows first if the tool does not.

Reply on this branch with counts only (no secrets).
