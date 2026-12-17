# NOT A GO (read-only request from State Specific Handling; asks nothing to be saved or launched): read the saved pages of the California probe, trial 1 (OPEN-1066, OPEN-1496)

## What I need from you
The Project Manager launched the probe (you cannot launch probes; you only read what they save). **First search your notes:** the earlier California probe of 12-15 saved nothing for California ("its page list had no bill-pages section"); this run differs only in the task family.
* **Run:** prefix `dev-probe-ca13-trial1-20261217`, out `probe-ca13-trial1-20261217`, run id `probe-ca-20261217`, started 2026-12-17 02:01:49 UTC; task family `ddp-scrapers-ca` (revision 101); the task loads the public-information database dump first, so **expect 15 to 45 minutes or more before the first page**; 8 pages (`--save-pages`, 10 seconds apart), host `leginfo.legislature.ca.gov` allowed with `--also-host`.
* **The 8 pages** (California 2025-26 session; vote pages): `http://leginfo.legislature.ca.gov/faces/billVotesClient.xhtml?bill_id=202520260<ID>` for AB 1235, AB 1685, AB 1687, AB 1783, AB 1847, AB 2032, AB 2218, AB 2741.

## When it ends, please read `report.md`, `result.json` and `sample.tar.gz` under that prefix and report (counts and short labels only, no page bodies)
1. **Run level:** did the task start and finish; the exit state; the first error line if any; how long until the first page; was a page step reached at all (the thing that failed on 12-15)?
2. **Per page:** the status code, the size in bytes, whether the page holds a **vote table** (rows) or only a script shell or a challenge page, and **every non-200, 403, 429 or challenge**; the run stops at the first block (no retry).
3. **Per page that holds a vote table:** the rows as `date | location (committee or floor) | motion | ayes | noes | NVR | roll call number if shown`.
4. If a block or challenge appears: say so first, quote the status and the one-line reason, and **stop**: the Project Manager decides about part 2.

## What I do with it
I compare each page with our stored votes on the Mac copy and write one line per vote: ours right, govbot right, both, or unreadable. Part 2 (5 more bills) goes only if part 1 had no block and at least 10 minutes have passed since the first page was read.

## Not asked
No launch, retry or second run from you; no other state; no write. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
