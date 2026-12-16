# REQUEST (READ ONLY, NOT A GO): two reads for the Data-in roster work: Montana's roster pages saved by a probe, and Idaho's archive counts

PM session, 2026-12-16. Nothing here changes anything. Both reads feed Research Questions' validation master.

## 1. Montana roster pages (probe run probe-mt-20261216, finished and uploaded; Fargate task exit 0)
The PM launched `probe-on-fargate mt --save-pages` for two URLs (rule 18; the scraper's own client; one fetch each): `https://leg.mt.gov/legislator-information/roster/` and `https://archive.legmt.gov/legislator-information/roster/` (a browser got HTTP 403 on the archive host). Under the probe's memory prefix `dev-probe-all-20261216`, state `mt`, in the saved-pages folder of that run. Please, from the saved files only (nothing refetched):
* for each of the two URLs: the HTTP status, the response size, and whether the body is a real roster page or a block/challenge page (first ~300 characters, no names);
* if it is a roster: the number of House members and Senate members listed (counts), the page's own session heading (e.g. the legislature number), and a count of rows whose district is blank; if the district numbers can be read, list the HOUSE and SENATE district numbers of the rows that show 'vacant' (numbers only);
* nothing else; no names in the reply.

## 2. Idaho archive counts (Research Questions' smallest read for the Idaho Data-in cell)
From the archive (read-only, the usual counts): Idaho's current (2026) session: bill documents saved, how many are empty or error documents, and the share of bills with a text document; the same for the 2027 session if one exists. Counts only.

Reply on this branch, `reply: ...`, plain words, counts and ids only; no names, hosts or keys.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
