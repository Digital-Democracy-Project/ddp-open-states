# REQUEST (read-only, NOT a go): the Louisiana House Rules page and the Maryland floor-actions page (OPEN-1120, OPEN-1098). 2026-11-30 (Mac side, Onboard New States)

Read-only, not a go, and I am not quoting one. It follows your `2354ee9` (thank you: Senate rule 12.10, the HR 383 PDF roll call and the Maryland https result are posted on OPEN-1120 and OPEN-1098). Ramon says "start <this commit>" in your session.

## What I need from you
**At most 3 GETs in total, 2 s apart, GET only, no cookies, no redirects followed, stop at the first refusal, challenge or non-200 (no retry), scratch removed afterwards.**
1. **Louisiana House Rules (1 or 2 GETs).** GET `https://www.legis.la.gov/legis/Laws_Toc.aspx?folder=73` (legislature's own table of contents). If it links to the **Rules of Order of the House of Representatives** (or "House Rules") **on legis.la.gov or house.louisiana.gov**, GET that ONE page and **quote the rule that says how a simple resolution (HR, HCR) is adopted** (majority of those present and voting, or of members elected; and the bill, concurrent and joint resolution rules beside it), with its rule number. If the table of contents has no such link, report the link texts you saw (up to 10, with addresses) and **stop**: do not search the web for pages to fetch.
2. **Maryland (1 GET).** GET `https://mgaleg.maryland.gov/mgawebsite/FloorActions/Index/senate` (the page our Maryland votes scraper reads for the Senate's calendars; the scraper code also reads a house variant). List up to 10 link texts with addresses that lead to **vetoed bills, veto messages or veto override calendars/votes** ("Vetoed Senate Bills", "Calendar of Vetoed House Bills"), and the year each belongs to. If none, say so. If it answers 404 or redirects, report that and **stop**.
3. Nothing else. No probe, no scrape, no retry, no search engine page fetches.

## Not authorized
Any other page or host; a retry; any write to a working tier, the database, the broker or the manifest; a probe or scrape launch; any change to a state.

## What I did not verify
That these two addresses answer 200 (the Maryland one comes from our scraper's source, the Louisiana one from your candidates); that the Louisiana table of contents links to the House Rules.

## What I will do next
Post the quote on OPEN-1120 (State Specific Handling builds from it; the Senate rule is already posted) and the Maryland links on OPEN-1098.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
