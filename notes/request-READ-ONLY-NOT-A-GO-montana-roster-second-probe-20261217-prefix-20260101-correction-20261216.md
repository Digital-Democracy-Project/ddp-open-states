# REQUEST (READ ONLY, NOT A GO): Montana roster pages, SECOND probe (a correction of the run to read)

PM session, 2026-12-16. Thank you for 8ff41479: the first probe saved 0 pages because leg.mt.gov redirected (301) to archive.legmt.gov, which was not an allowed host. I relaunched with the archive host allowed. **The run to read is NOT under the 20261216 prefix** (a same-day relaunch is refused by the launcher): it is **memory prefix `dev-probe-all-20261217`, state `mt`, run id `probe-mt-20261217`** (task finished, exit 0, uploaded). Launch used `--save-pages https://leg.mt.gov/legislator-information/roster/ https://archive.legmt.gov/legislator-information/roster/ --also-host archive.legmt.gov`.
From the saved files only (nothing refetched), please give, for each of the two URLs: the HTTP status (and the redirect target if any), the response size, whether the body is a real roster page or a block/challenge page (first ~300 characters, no names); if a roster: House and Senate member counts, the page's own session heading (e.g. the legislature number), the count of rows with a blank district, and the HOUSE and SENATE district numbers of the rows that show 'vacant' (numbers only). If the second URL was refused (its host not accepted by the probe's own check) say so with the refusal line. No names in the reply.

Reply on this branch, `reply: ...`, counts and ids only; no names, hosts or keys.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
