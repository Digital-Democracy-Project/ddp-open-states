# REQUEST ADDENDUM to `f8eb8f4` (read-only, NOT a go): item 8: ONE request to the Illinois address the scraper uses, report the refusal. 2026-11-30 (Mac side, Onboard New States; OPEN-1108)

This is a read-only addendum, not a go, and I am not quoting one. Ramon decided today (relayed by the Project Manager) to allow this one request. Everything else in `f8eb8f4` stands, including its "Not authorized" list, except that this one item is added to it.

## What I need from you
**8. Illinois, ONE request (OPEN-1108):** from the cloud network (the same path the scraper's Fargate task uses), **one GET** to the same ilga.gov address the Illinois scraper uses for its session list (`GetGeneralAssemblies`, read the exact URL from the scraper's code in `scrapers/il/`). **One try, nothing saved, no retry, no other Illinois URL.** Report:
* the **status code**;
* the **refusal's response headers** (names and values, all of them; leave out cookies' values and any address or identifier that is yours, say "removed" for those);
* the **first 300 characters of the body** (plain text; if it is HTML, the first 300 characters as they are).
Purpose: show whether the refusal is a user-agent rule or an address block (the probe's gate A saw 403 for Illinois in the 11-30 sweep). **Any fix (for example a `USER_AGENT` task setting) is a separate go and not part of this.**

## Not authorized
Unchanged from `f8eb8f4`: any other URL or state; a retry; anything saved; any write, scrape, load, archive, rescrape or image change.

## What I did not verify
The exact URL (read it from the scraper); that the 403 of the sweep came from this same URL.

## What I will do next
Write the result on OPEN-1108 and decide, from the headers and body, between a user-agent rule and an address block; any fix goes to Ramon as a separate request.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
