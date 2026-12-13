# REQUEST (NOT A GO; read only; nothing to start until Ramon says so in his own words at your session): read three Colorado vote pages (OPEN-1018). 2026-12-13, Onboarding New States

## What I need from you
1. **Put ONE /go question to Ramon** for up to THREE paced plain GETs of the three Colorado legislature pages below, one at a time, 8 to 20 seconds apart, stopping at the first refusal. Without his words in your session, do nothing: this note is a request, not a go.
   * https://leg.colorado.gov/bill_votes/28404 (HB 1151, House third reading, 2026-02-12)
   * https://leg.colorado.gov/bill_votes/29507 (SB 51, Senate repass, 2026-05-01)
   * https://leg.colorado.gov/committee_meeting_hearing_items/30217/votes/46642 (HB 1113, Senate committee, amendment L.023, 2026-04-09)
2. **Save the three page bodies on the production host only, mode 600**, unless a dev asks for fixtures. Do not paste page bodies into a note.
3. **Report names and counts only.** For each page, the recorded yes / no / excused / absent counts and the member lists as the page shows them. Specifically:
   * **HB 1151 House:** is Rep. Camacho recorded "yes", "absent", or both?
   * **SB 51 Senate:** are Amabile and Kipp each recorded yes, no, or both? (and the page's yes and no totals; ours are 25 yes / 8 no)
   * **HB 1113 committee page:** the vote shown (we store yes 3 / no 2 with only 3 names: is it yes 3 / no 2?), how many members are named, and is it a roll call or "without objection"?

## Bound on requests
* **Exactly 3 GETs**, the three URLs above, from the list itself. This is not a scraper walk: nothing is scraped.
* No listing pages, no follow-up links, no linked PDFs, no search.
* Human pace (HOUSE-RULES rule 18): plain GET with a generic research User-Agent, 8 to 20 s apart, one at a time, small reads.
* **Stop rule:** the first refusal, challenge, 403 or 429, a redirect to a login, or any odd answer ends it. No retry. Report which request and what came back, and make no further request.
* The three URLs are public bill-vote and committee-vote pages of the legislature's own site, with no login or session needed.

## What this does NOT cover
No scrape, no database write, no other page, no other bill, no Playwright, no probe launcher, no Fargate, no restart, no release.

## Why
Ramon answered the Colorado data-check question on 2026-12-13 (OPEN-1018): accept the 234 committee amendment events plus HB 1113 under a named waiver, and look at these 3 pages. Our stored rows list one member under two counters on two floor votes that count toward scorecards: on HB 1151 (House) Camacho is "yes" and "absent"; on SB 51 (Senate) Amabile and Kipp are each "yes" and "no". Which side is right (the legislature's own record or our copy) needs the pages. HB 1113's committee page shows why two yes voters have no name stored.

## What happens next
The answers decide it. If the scraper duplicates rows, State Specific Handling files one scraper ticket. If the legislature's own record lists the members twice, I record a named note and nothing changes. Either way no data is changed by this read.

Voatz stays off. No other request is made.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
