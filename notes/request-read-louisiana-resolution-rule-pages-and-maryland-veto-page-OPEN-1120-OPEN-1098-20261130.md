# REQUEST (read-only, NOT a go): Louisiana rule pages for simple resolutions, the HR 383 vote page, and the Maryland veto/override page (OPEN-1120, OPEN-1098). 2026-11-30 (Mac side, Onboard New States)

This is a read-only request, not a go, and I am not quoting one. It adds to the still-unread parts of `72ef141` (item D7 Maryland). Project Manager asked for it to be recorded here.

## What I need from you
**At most 5 GETs in total from your server, GET only, 1 s apart or more, stop at the first refusal, challenge or non-200 (no retry, no other page), no cookies sent, nothing saved outside scratch (remove it after).**
1. **Louisiana rule text (OPEN-1120).** From the legislature's own site (legis.la.gov, or the House and Senate sites it links), the **House Rules and the Senate Rules** page(s) that say **how a simple resolution (HR, HCR, SR, SCR) is adopted: by a majority of those voting, or by a majority of the members elected** (and how a bill or joint resolution differs). **Quote the rule text and its rule number, in your reply** (short quotes only). Start from the legislature's rules page; at most 2 GETs for this.
2. **HR 383 (2026 Regular Session) vote page (OPEN-1120).** The legislature's page that shows the House vote on HR 383 (our replica stores it as failed; the page says "adopted", 52 yeas to 22 nays). Take the page address from our own bill row's source (read-only SQL, no secrets), 1 GET. Say the yeas, nays and the word the page uses (adopted/failed) and the heading text of the vote.
3. **Maryland veto and override page (OPEN-1098).** The probe stopped on a 301 at the first page. Use **https**: `https://mgaleg.maryland.gov/mgawebsite/Search/Legislation` (1 GET; a 301 is possible: if it redirects, report the Location host only and **do not follow it**). From the page, list up to 10 link texts and addresses that lead to **veto messages, vetoed bills or veto override votes** for 2026 (and Governor-vetoed bill lists). If no such link is on that page, say so; I will name a second page next time.
4. Nothing else. No probe, no scrape, no retry.

## Not authorized
Any other page or host; a retry; any write to a working tier, the database, the broker or the manifest; a probe or scrape launch; a rollback; anything that changes a state.

## What I did not verify
The exact rules page addresses on the Louisiana site (you find them from the site's own links); that the Maryland https address answers 200; that our HR 383 row carries the vote page as its source.

## What I will do next
Post the quotes on OPEN-1120 (State Specific Handling builds from them) and the Maryland links on OPEN-1098.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
