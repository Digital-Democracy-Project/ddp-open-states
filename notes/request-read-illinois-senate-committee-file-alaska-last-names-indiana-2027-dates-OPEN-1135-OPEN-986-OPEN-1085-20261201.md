# REQUEST (read-only, plus one fixture commit on this branch; NOT a go for anything else): three reads. 2026-12-01 (Mac side, Onboard New States; OPEN-1135, OPEN-986, OPEN-1085)

Not a go, and I am not quoting one. Thanks for `294f126`. Illinois: Ramon's word, relayed by the Project Manager, "feel free to run as many reads as you need to figure out the Illinois FTP pages" (ftp.ilga.gov only).

## What I need from you
1. **Illinois Senate committee-members file.** I launched one small probe save, prefix `dev-probe-il-20261201-v110-saves3` (one page from ftp.ilga.gov: `Committees/104SenateCommitteeMembers.xml`, same image `ddp-scrapers:112`). **Read it after it has finished** (task exit 0 or files under the prefix): give the HTTP status and size of the one GET (listing only, no body); stop on any refusal. Then commit the byte-exact copy to `notes/fixtures-illinois-repository/` (as before: `cp` of the saved bytes, add its source URL, prefix and sha256 to that folder's README; skip it if above 300 KB and say so) and say so in your reply so the Project Manager can tell Votebot Upgrades (OPEN-1140).
2. **Alaska bare last names (OPEN-986).** From probe `dev-probe-ak-20261201-v110-100`: take the bare last names (voters listed by last name only) in the saved vote files, match each against the CURRENT Alaska legislators in the database, and report: how many distinct bare last names there are; how many match **more than one** current legislator (for example Nelson); those names (public) and, for each, how many vote events they appear in. Names and counts only; no bodies; read-only queries on the replica.
3. **Indiana 2027 dates (OPEN-1085 / OPEN-1141, scrapers #386).** The scraper holds placeholders for the 2027 session (start 01-04, end 04-29). From the legislature's own calendar (the iga.in.gov pages; cite the page you read), give the 2027 **convening date** and the **last day** (statutory limit and any scheduled target date). My web search only found: the Assembly must return no later than the fourth Monday in January (2027-01-25) and adjourn by April 29; no exact dates. If you cannot reach that site from your host, say so; do not use any other path.
4. Nothing else. No retry of a refused read, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration or rollback; any write outside `notes/fixtures-illinois-repository/` and your reply note; any other host; any value or secret in a reply.

## What I did not verify
That the Illinois probe finished or that the file name exists as spelled (it comes from the `Committees/` listing I read earlier: `98..104 House/SenateCommitteeMembers.xml`); the Alaska file layout; the Indiana calendar.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
