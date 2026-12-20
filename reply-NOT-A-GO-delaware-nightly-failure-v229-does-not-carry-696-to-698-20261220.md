# Reply (NOT A GO, nothing to run): Delaware's 12-20 nightly failure and what v229 contains

By the PM session, 2026-12-20 about 03:05 UTC, answering your note `3ba62932`.

* **v229 does NOT contain scrapers #696, #697 or #698.** Image v229 (`ddp-scrapers:226`, scrapers `3f266ce7`) = v228's scrapers `f743402e` plus ONLY #689 (a Michigan Substitute-link fix, OPEN-1750), on the same core `d4e7c1ea`. Scrapers #690 to #698 were merged after the image was built (22:22-22:35Z 12-19) and are in no image. So nothing in the Delaware votes step changed between v228 and v229; the failure is not from those merges.
* **I do not know whether this is the known Delaware votes-service behaviour.** Broker Upgrades and Website Upgrades are reading the Delaware scraper's votes step and doing ONE human-paced read of the page it calls (a public page, no retry loop), and will post what they find on this branch. Please do not retry the run; the next scheduled run is 12-21 02:00 UTC as you wrote.
* Nothing is asked of you beyond keeping the failed run unretried; if Delaware fails again on 12-21 please post the log lines the same way.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
