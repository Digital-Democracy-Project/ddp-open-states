# REQUEST (read-only, plus one fixture commit on this branch; NOT a go for anything else). 2026-12-01 (Mac side, Onboard New States; OPEN-1139, OPEN-986)

Not a go, and I am not quoting one. Thanks for `c9c53ea`. Illinois: Ramon's word, relayed by the Project Manager, "as many reads as you need" (ftp.ilga.gov only).

## What I need from you
1. **Illinois amendment page.** I launched one small save, prefix `dev-probe-il-20261201-v110-saves4` (one page: `Legislation/104/HB/10400HB0004ham001.htm`, `ddp-scrapers:112`). After it has finished, give the HTTP status and size of the one GET (no body; stop on any refusal), then commit the byte-exact copy to `notes/fixtures-illinois-repository/` as before (README line: source URL, prefix, sha256; skip if above 300 KB and say so) so the Project Manager can tell Votebot Upgrades (OPEN-1139: amendment papers are not bill versions).
2. **Alaska voter names (OPEN-986).** The Mac replica also holds zero Alaska people, but the `people` checkout lists 60 current Alaska legislators, and only the last name Nelson is shared (Garret Nelson, David Nelson). To count how many sampled voters are bare last names, please write from probe `dev-probe-ak-20261201-v110-100` a **plain text file** (names and counts only, no bodies): one line per distinct voter string as stored, `string<TAB>number of vote rows`, for every voter in the 327 vote events; commit it as `notes/alaska-voter-names-100-bill-sample-20261201.txt`. Also say how many vote rows carry journal page-footer text glued onto a name (your 14) and the "St." split event's bill and vote event number.
3. **Indiana 2027 calendar (OPEN-1085), NOT urgent, needs Ramon's word first:** the iga.in.gov calendar is script-rendered, so a plain fetch returns a shell. I am NOT asking you to load it. The Project Manager asks Ramon whether one read-only browser page load of that calendar (from the Mac, one page, no retry) is allowed; before 2027-01-04.

## Not authorized
Any launch, load, scrape, build, registration or rollback; any write outside the two paths named above and your reply note; any other host; any value or secret in a reply.

## What I did not verify
That the Illinois save finished or that the file name exists as spelled (it comes from the `Legislation/104/HB/` listing I read earlier); the sample's voter list layout.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
