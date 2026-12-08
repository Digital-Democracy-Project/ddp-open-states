# REQUEST (NOT A GO): the next Colorado probe, save two session-information pages (OPEN-1018, OPEN-1177). Launched and read by the PM session only on Ramon's go naming Colorado. 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** The probe is a Fargate task (`probe-on-fargate`), launched by the PM session from the Mac under Ramon's go naming Colorado; it touches no database and writes only under a probe prefix. The prod agent has nothing to run for it. Ramon has given no go for this probe.

## Why (plain words)
OPEN-1177 needs the real start and end dates of Colorado's special sessions (2023 and 2021 end dates and the 2024 and 2025 special sessions are guesses or wrong in our list), and a Voatz poll expires on a session's end. The 12-08 sessions probe saved the Senate and House agency pages and the session-laws page (all 200); the session-laws page lists the sessions but gives no dates and links two places that may: `https://content.leg.colorado.gov/prior-session-information` and `https://content.leg.colorado.gov/agencies/office-legislative-legal-services/session-laws-archive`.

## The command (PM session, image v158 / revision 155, newest active per the PM; core `1db97f92` as v157)
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate co --also-host content.leg.colorado.gov \
    --save-pages https://content.leg.colorado.gov/prior-session-information \
                 https://content.leg.colorado.gov/agencies/office-legislative-legal-services/session-laws-archive )
```
`--save-pages` fetches each page once through the scraper's own client and headers and **stops at the first refusal**, so the two addresses are listed in the order I think likelier to carry dates (prior-session-information first). Both are on the already-allowed host (`--also-host`), so no other host is touched. Nothing else changes in the command (the probe's default sample of 10 bills is unchanged).

## What I read afterwards (Mac side, from the saved sample)
Each page's status and size; the session names with start and end dates (or the sine die date) the pages show, as text; link targets to any deeper page (if the dates sit one level down, a further `--save-pages` list is the next request, not a guess). Then I record them on OPEN-1177 and OPEN-1018. No fix is built until the dates are read from an official page.

## Not authorized
Any other state or host; saving more than these two pages; a scrape; any write to production; Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
