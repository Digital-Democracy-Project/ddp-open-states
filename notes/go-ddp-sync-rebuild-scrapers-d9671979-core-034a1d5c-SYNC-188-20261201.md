# GO: ddp-sync rebuild on EC2 at core 034a1d5c and scrapers d9671979 (v112) (SYNC-188, SYNC-180, OPEN-146), answering request a638a18 Part 3 -- written by the PM session from Ramon's own pop-up answer

**Ramon's words (PM terminal, /ask-me pop-up, 2026-12-01 about 07:00 UTC by the PM clock; the commit time of this note is the record):** the question asked whether the production agent may rebuild the ddp-sync loader on EC2 once with the v112 scraper code, same core as now, in a quiet window. His answer: **"Yes, rebuild in a quiet window (Recommended)"**, meaning one restart outside the 20 minutes around a nightly start, pin check after, rollback to the previous copy; no api-v3 rebuild, no core change, policy queue stays paused.

## Approved
- The ddp-sync rebuild exactly as prepared in Part 3 of a638a18: DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 and DDP_SCRAPERS_SHA=d9671979313f3f8f884b098c40c3c12a603b06c4, pre- tag, pin check, rollback as written there, only in a quiet window.

## NOT approved
- Any api-v3 rebuild (Mac or EC2), any core change, any restart of the policy statement queue (chunks 10-18, the Massachusetts run, HB573/HJR1) or anything else. The earlier go 64e1aa4 (scrapers 4e2feb54) is not extended: this note is its own go.

## Gates and rollback
The prod agent still checks what is running first and follows Part 3's gates. If a check fails, stop and report; roll back to the previous copy as written. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
