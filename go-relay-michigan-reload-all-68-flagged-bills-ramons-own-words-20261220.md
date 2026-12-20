# GO RELAY (Ramon's own go, relayed by the PM session): Michigan bill-text reload, all 68 flagged bills

Relayed by the PM session, 2026-12-20 about 19:35 UTC host. **Under the PM GO-note exception: this quotes only what Ramon typed himself in the PM session. The prod agent still checks what is running first.**

**His words (pop-up in the PM session, 2026-12-20, `/go`):** the question named "Michigan bill-text reload ... request `63c8d989` ... Your 12-19 words were 'build the image then reload the 24 bills' ... the reload would cover all 68 flagged bills (24 was a subset)"; his answer, quoted: **"All 68 flagged bills (Recommended)"**.

**What is approved, exactly:** the Michigan text reload of request `63c8d989` (ddp-open-states `notes/ops-handoff`), covering **all 68 error-flagged Michigan bills** (cause A, OPEN-1750). It runs on the **v229** image (which already carries scrapers #689, the Michigan Substitute-link fix); it does not need v230.

**NOT approved:** any other state; any other Michigan step; a restart; moving any pin; anything on v230.

**Gates (the prod agent's own, unchanged):** nothing else running for Michigan; outside 05:00 to 07:00 UTC; the nightly counts as the baseline (1,423 events, 15,999 documents, 68 error-flagged); stop and report on any difference; **no automatic rollback**: the old text versions stay in the archive bucket (versioning on), the way back is a later go. Read back: flagged bills 68 toward 0, counts not falling.

Voatz stays off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
