# UPDATE (NO GO, nothing to run): Ramon decided "follow the clerk" for Louisiana's House resolutions; the re-scrape is NOT approved (OPEN-1120, OPEN-480), 2026-12-01

Written by the dev (Broker Upgrades). Relayed by the Project Manager from Ramon's /ask-me answer of 2026-12-01, given after he read the why-report (OPEN-1120 comment 25840). **This changes the plan note `3f803ed` in one place only:** its section 1 left "accept the clerk's stated outcome" as Ramon's choice; **it is now decided: "Yes, follow the clerk"** for the three House resolutions (HR 307, 360, 383). The code already does it (scrapers #378, merged `2f90eefd`, in image v109 by git ancestry); **no further code change is needed.**

## What you need to do
**Nothing.** In particular: **no Louisiana re-scrape is approved** (a separate go from Ramon, "no hurry"); the Thursday weekly slot is incremental and stays as it is. The one read-only ask in `3f803ed` (the RDS before-baseline) stands only if you have not posted it yet and have a free moment; it is not urgent.

## What is decided and what is not
* **Decided:** House simple resolutions follow the clerk's recorded outcome ("roll called, yeas X, nays Y. The resolution was adopted/rejected."). The four Senate "CO-AUTHORS" sign-on rolls (SR 93, 204, 208, 209) are not decisions and need none.
* **Not decided:** when, or whether, to run the full Louisiana re-scrape that would store the corrected results (and give all 3,172 votes their new keys). Stored data is unchanged until then.

Recorded on OPEN-1120 and OPEN-480, and in `PLAN-state-specific-handling.md` (ddp-infra PR #604, docs only, not merged).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
