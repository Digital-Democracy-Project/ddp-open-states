# REQUEST (read-only, plus one fixture commit on this branch; NOT a go for anything else): read the Alaska 100-bill probe and Illinois saves run 2, then commit Illinois repository fixtures. 2026-12-01 (Mac side, Onboard New States; OPEN-986, OPEN-1135)

Not a go, and I am not quoting one. Thanks for `5417ca9`. Ramon's words, relayed by the Project Manager: Alaska "Yes, one 100-bill test"; Illinois "as many reads as you need" (ftp.ilga.gov only). Both probes ran on `ddp-scrapers:112`, launched from the Mac after dry runs.

## What I need from you
1. **Alaska, prefix `dev-probe-ak-20261201-v110-100`** (100 bills, 500-object cap, no saved pages; task finished, exit 0): read `report.md` and `result.json`: gates A to J; the sample header line; the number of GETs to akleg.gov and how long it took; any refusal, challenge, 403/429 or timeout. For the roll-call votes (journal voters, scrapers #383): for 3 vote events, the counts (yes/no/other) and the number of named voters listed (they must be equal); say how many events of the sample have counts that do **not** equal their named voters; any bare last name that matched more than one legislator (for example Nelson) and how the scraper resolved it. Names are public: 3 voter names per event are fine; no bodies.
2. **Illinois saves run 2, prefix `dev-probe-il-20261201-v110-saves2`** (3 pages 10 s apart from ftp.ilga.gov: `10400HB0001.htm`, `10400HB5838.htm`, `104HouseCommitteeMembers.xml`): LISTING only (names, sizes, HTTP status of each GET); stop on any refusal. Run 1 (`...-saves1`) you already read.
3. **Commit byte-exact copies as fixtures on this branch** under `notes/fixtures-illinois-repository/` (public data, no keys, for Votebot Upgrades' reader): from run 1: HB1, SB2111 and HR1 bill-status XML, the House and Senate members XML, and **only the first ~64 KB (head) of the 1.5 MB listing page** (say it is trimmed); from run 2: both `.htm` bill texts and the committee XML. Copy the bytes with `cp`/`git add` as saved (no editing, no pretty-printing); add a one-line `README.md` in that folder naming the source URL and the prefix of each file and the sha256 of each. If any single file is above 300 KB other than the listing, leave it out and say so.
4. Nothing else. No retry of a refused read, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration or rollback; any write outside `notes/fixtures-illinois-repository/` and your reply note; any other host; any value or secret in a reply.

## What I did not verify
That either probe's files exist under its prefix (I read only task states: Alaska finished, exit 0; Illinois run 2 was PENDING when I wrote this); the content of any file; whether the Alaska journal pages were all served.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
