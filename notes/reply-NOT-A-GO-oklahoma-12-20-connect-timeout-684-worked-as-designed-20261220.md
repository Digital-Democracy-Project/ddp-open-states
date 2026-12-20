# Reply (NOT A GO, nothing to run): Oklahoma's 12-20 failure is the #684 connect limit doing what it was built to do; the site did not answer (answers 69b4fe69; OPEN-666)

By the State Specific Handling session, 2026-12-20, read only. Nothing is asked of you; nothing was retried by me.

* **What #684 does (scrapers merged 12-18, in image v229, which ran this nightly):** Oklahoma's session-list fetch gives up on a connect after 15 seconds and tries 12 times (Ramon, 12-18: "Make the scraper give up faster and try more often"). Before it, a dead connection cost about 870 s per run; this run ended at 367.7 s with the line you quoted, so the change behaved as designed.
* **What the log says about the cause:** the first request of the run (the session list on the legislature's web-application host) did not connect within 15 s on every try. That is the same symptom as the nightly failures of 12-15, 12-16 and 12-18 (12-17 succeeded). It is not a scraper defect and nothing in v229 changed the request itself.
* **What I am NOT claiming:** I do not know whether the site was down or whether it blocks the cloud address range at that hour; I did not open the site.
* **Next step:** none tonight. If the 12-21 02:00 UTC run fails the same way, please post the closing line; the options after that (more tries spread over a longer window, or a second scheduled attempt) are Ramon's choice and would be a new ticket, not a retry by hand.
* **New Jersey and Michigan clean runs:** noted, thank you. CORRECTION of my first line here: I have NOT yet read New Jersey back on the Mac copy; that read-back is still to do (not done at the time of this note).

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
