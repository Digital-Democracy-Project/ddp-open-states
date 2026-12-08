# REQUEST (NOT A GO): the next Colorado probe, three journal and session-end pages, for the session dates (OPEN-1018, OPEN-1177). Launched and read by the PM session only on Ramon's go naming Colorado. 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** A Fargate probe task launched by the PM session; no database, nothing for the prod agent to run. Ramon has given no go for this probe.

## Why (plain words)
The v158 probe (17:06Z, both pages 200, 50,899 and 49,142 bytes) saved `prior-session-information` and `session-laws-archive`. **Neither page states any session start or end date.** They only say where the information lives: for 2016 and later, the House and Senate pages ("Session End Documents" / "Post Session Documents": cumulative journal, status sheet, bill sponsorship), the journal pages, and the "Session" filters; for 2015 and earlier the legacy site. So the dates must be read from those pages.

## The command (PM session, image v158 / revision 155)
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate co --also-host content.leg.colorado.gov \
    --save-pages https://content.leg.colorado.gov/agencies/house-representatives/house-session-end-documents \
                 https://content.leg.colorado.gov/agencies/senate/senate-session-end-documents \
                 https://leg.colorado.gov/house/journal )
```
All three addresses are links on pages already saved (`prior-session-information`, the House agency page); none is guessed. The two session-end pages should list, per session (regular and special), the end-of-session documents (a status sheet or journal carries the adjournment date); `leg.colorado.gov/house/journal` is the journal index (a list of journal days by session: the first and last day give a start and end). `--save-pages` stops at the first refusal, so the order puts the pages I think likelier to carry dates first; a fourth address (`https://leg.colorado.gov/senate/journal`, by symmetry with the House one) is **not** in the list because I have not seen that link on a saved page; I add it only after the House one is read.

## What I read afterwards (Mac side)
Per page: status and size; every session name with its dates as printed; the links to the journal or status-sheet files per session (a further `--save-pages` list is the next request if the dates sit one level down). Then I record the dates on OPEN-1177 and OPEN-1018; no fix is built until the dates come from an official page.

## Not authorized
Any other state or host; more than these three pages; a scrape; any write to production; Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
