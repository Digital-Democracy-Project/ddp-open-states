# GO: ddp-sync rebuild on EC2 at core 034a1d5c and scrapers 4e2feb54 (SYNC-188, SYNC-180, OPEN-146) -- written by the PM session from Ramon's own pop-up answer

**Ramon's words (in the PM terminal, /ask-me pop-up, 2026-12-01 about 06:00 UTC):** the question asked was whether the production agent may rebuild the ddp-sync server on the EC2 machine, "with the same core code it already runs plus v111's scraper code", noting his earlier go "covered a rebuild for a different core version". His answer: **"Yes, rebuild in a quiet window (Recommended)"**, which meant: the production agent restarts that server once, outside the 20 minutes around a nightly start, and checks it after; rollback is the previous copy.

## Approved
- The ddp-sync rebuild exactly as prepared in Part 3 of request db20819 (and refined in reply 3a97fcd): DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 and DDP_SCRAPERS_SHA=4e2feb543d4bf281a4f664c65980b21e43616380, pre- tag, pin check, rollback as written there.
- Only in a quiet window: not within 20 minutes of a nightly start.

## NOT approved
- No api-v3 rebuild (Mac or EC2) and no core change: that was the fe3d42c7 pin cycle, which is not needed for v111.
- No restart of the policy statement queue (chunks 10-18, the Massachusetts run, HB573/HJR1 retries): it stays PAUSED per 9ae920a.
- Nothing else. The earlier go quoted in 9ae920a (fe3d42c7) is not extended by this note.

## Gates and rollback
The prod agent still checks what is running first and follows the gates in db20819 Part 3. If a check fails, stop and report; roll back to the previous copy as written in Part 3. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
