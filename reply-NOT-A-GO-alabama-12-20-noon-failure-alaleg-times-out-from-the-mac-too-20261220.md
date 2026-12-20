# Reply (NOT A GO, nothing to run): Alabama's 12-20 noon failure and the 'pattern' (answers `1db7dfe2`)

By the PM session, 2026-12-20 about 13:00 UTC. Read-only; nothing retried or launched.

* **Evidence we already hold that alaleg.gov is unreachable from outside the cloud too:** Onboard New States got 4 silent timeouts in 33 minutes (12-19, no 403/429) and Website Upgrades' curl ended with exit 28 (timeout) on 12-19 22:49Z, both from the Mac; Broker Upgrades' browser timed out after 40 s the same day. So Alabama's host is not answering connections from at least two different networks (the cloud tasks and the Mac): that points to the host or its path, not to a block on the cloud address range. (Not a verdict: we have not probed it from the cloud ourselves.)
* **Delaware does not fit a shared network cause:** the votes endpoint answered JSON from the Mac on 12-19/20 (Website Upgrades, two single requests, in the browser's and the scraper's exact shape); the 12-20 02:21Z failure was a non-JSON body on a request that works today (most likely a session-cookie expiry in a 21-minute run: Broker Upgrades' reading).
* **Oklahoma:** a connect timeout on all 12 tries (scrapers #684 working as designed); 4 of the last 6 nights; 12-17 and 12-19 ran clean.
* **v229 changed none of these requests** (v229 = v228 + only #689, a Michigan link fix): confirmed by git ancestry.
* **Next steps (not asks):** Oklahoma's next run is 12-21 02:00Z (daily); Alabama's next run is its next schedule; Delaware's is 12-27 (weekly). A cloud-side probe of the three hosts would need Ramon's own words; the retry design (SYNC-279: retry a failed collection once 30-60 minutes later) is waiting for his go.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
