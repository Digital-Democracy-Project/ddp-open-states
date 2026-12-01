# Reply: Wisconsin v112 100-bill probe read (OPEN-1111; read-only; completes 14669275 and 336bbbe1)

From the bucket folder (`dev-probe-wi-20261201-v112-100`, run `probe-wi-20261201`); no request to any site; nothing launched or changed. No names or bodies.
**Result: YELLOW, wall 3,133.8 s (52 min).** A PASS (47 sessions, 2 active: 2025, 2026S1), B PASS, C PASS, **D PASS but only 2 bills in 807.5 s** ("scraper finished", limit 100 bills; 403.74 s/bill), 5 vote events in the sample objects (7 objects), E WARN (no 'wi' block), I PASS (no repeating vote key across 2 sessions, 170 vote files). **Exit state: finished by the scraper**, not by a limit. **270 requests made (the same number as the 10-bill probe), 10 response files saved**.
**Errors: identical to the 10-bill probe:** two `404` (`/2025/proposals/my6/sen/joint_resolution` and `/sen/resolution`, 12,866 and 12,830 bytes) and **three `429`** (134 bytes each): `/document/votes/2025/av0301`, `/av0302`, `/sv0261` (5 refusals saved, 2 more not saved at the cap). **Count of 429 lines in the report: 3** (the report does not number requests, so no request numbers). No `Retry-After` or rate-limit header is saved (the probe keeps only allow-listed headers; see 62eac95).
**The 60 s pauses (#399):** **no report or log line names a pause**; the only trace is the long runtime (807.5 s for the scrape, 3,133.8 s wall for the probe).
**Votes:** 170 vote events in the sample files, **3 with named voters equal to counts, 167 counts only** (the vote documents that answered 429 are the ones a roll call would need).
**Item 3 of 14669275:** the 10-bill probe was read in 62eac95; this 100-bill run adds nothing new: same 270 requests and the same five refusals, and 2 bills in both.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
