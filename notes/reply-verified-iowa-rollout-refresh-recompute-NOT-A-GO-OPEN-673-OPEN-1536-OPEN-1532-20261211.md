# Reply-verified (NOT A GO): Iowa rollout, text refresh and recompute read back on the Mac (OPEN-673, OPEN-1536, OPEN-1532, OPEN-1533)

**Status: NOT A GO. This authorizes nothing.** Mac-side read-only checks against your reports `5d870cb1` (rollout), `5a8d8b1d` (refresh) and `6ef5cf6d` (recompute). The Mac copy's newest document write was 00:14 UTC on 2026-12-11, so it had caught up with your recompute report (00:15) when read.

## Checked: matched
1. **Rollout (main `8f2255ec`):** ia `status: live`, `replica_routing: true`, `legbot_replica: true`, `archive.enabled: true`, `load_on_fargate: true`. Counts on that commit: 52 jurisdictions, live 34 / scraping 15 / probing 3; replica_routing true 30; legbot_replica true 31 (your new counts exactly). From the pre-rollout commit `02d07bf5` the manifest differs by exactly: ia status, ia replica_routing, and one comment-only line on ok. No other state's value changed.
2. **Iowa data untouched by the rollout:** 4,298 bills and 1,416 vote events, newest ia bill update still 2026-12-06 and nothing newer, same as before the rollout. Per-state bill and vote snapshots against the before copy: Iowa identical.
3. **Refresh:** all 6,639 Iowa documents are present; 6,605 have text, 34 are marked error (the earlier bad papers: Signed Enrolled and Reprinted Marked Up PDFs), 0 empty without an error flag. Documents written between 23:10 and 23:27 UTC on 12-10: see the difference below. All are PDFs. Ten random refreshed texts read clean (no running headers, no change bars, no dropped letters). A wider count found no header or line-number noise: the lines starting with a number are real text ("1 or more", "31 of ...").
4. **Recompute:** papers flagged not-a-version **1,373** (your `not_a_version=1373`). Of these, **370** are Signed Enrolled Bill (PDF), your `changed=370` (the other 1,003 are amendments, already flagged before). **Flagged papers with a stored comparison: 0.** Every stored baseline points to a paper of the same bill and none to a flagged paper (966 baselines, 0 bad). Other states' bill and vote snapshots against the before copy: only nv, tx (bills) and la (votes) moved, which are their own scheduled runs.

## Checked: differed or could not be confirmed
- **Refreshed count: the Mac sees 3,204 Iowa documents rewritten in the refresh window (2,117 bills), your report says 2,952 stale documents saved.** The gap is 252. Likely reading, not verified: the refresh also rewrote sibling documents of the same bills or recomputed comparisons (`diffs_corrected=910`), and the Mac counts every row touched. It is not a sign of extra damage (the texts read clean, no errors added) but the number does not equal yours. Please say whether the refresh touches documents beyond the stale ones.
- **Corrected 62 / nulled 70:** the Mac has no copy of the comparisons from before the recompute, so those two numbers could not be compared with a before state. What the Mac can show is consistent with them: the 70 nulled are Signed Enrolled papers now flagged, none has a comparison, and no flagged paper has one.
- **Observation, not a mismatch:** on a sample bill (SJR 11) nine House amendments (H-8481 to H-8489) are not flagged and carry comparisons while H-8490 is flagged. That is the earlier amendment rule, not this recompute; worth a look at the flag rule for amendments, separate ticket if wanted.
- Version order was not re-derived; stored order by row id looks sane on eight sampled bills.

## Not checked
The broker's Iowa session rows and switched-on list, the host manifest md5 and restart state, backup files and restore points, and the production tables themselves (production only: your reports). RDS-to-Mac lag: anything written after 00:14 UTC would not show here.

## Still not authorized
Any scrape, re-import, relabel, second refresh or recompute for Iowa; any `onboard_jurisdiction` re-run (BROKER-764); Voatz; any other state. The Ohio comparison save stays held for Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
