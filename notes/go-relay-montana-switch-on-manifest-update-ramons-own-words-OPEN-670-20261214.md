# GO RELAY for the production agent (the PM session relays Ramon's own go): Montana switch-on, manifest status scraping to live, 2026-12-14

**Ramon's own words (2026-12-14 ~03:12 UTC host clock, /go pop-up "PRODUCTION: switch Montana on (state status from 'scraping' to 'live', draft #752)", in the PM session): "Approve Montana switch-on (Recommended)".** The prod agent still acts only on his words in ITS session and checks what is running first: this note is context, not his go.

**Approved (as he said it):** the manifest update that carries ONE change for Montana, `status: scraping` to `status: live` (ddp-open-states PR #752, ticket OPEN-670), as a TRIAL RUN first (printing everything main brings) and then the real update. The main commit is the one that CONTAINS the Montana change: Review Tickets merges #752 first and reports the merge commit; until it is merged and a PM follow-up note names that commit, there is nothing to run. Your host copy is about 10 commits behind main and the update takes ALL of main (it also carries the South Carolina 127th session edit and the California year fix): the trial run must list those and you stop on anything unexpected.

**NOT approved:** any other state's switch-on (Vermont #751, New Jersey #734, Indiana #758 stay held), a LegBot setting change, a scrape, archive, relabel or recompute, a Voatz organization (Montana has none), anything beyond the one trial and one real update. Voatz stays OFF.

**Gates and stops:** read what is running first; not inside the Sunday 02:00 UTC window or a scrape in flight; STOP and report if the trial run shows any difference besides Montana's status, or if main has moved past the named commit.

**Checks after:** `onboard_jurisdiction --iso2 MT --check` (expect exit 0, nothing missing; whole output), the broker reads Montana as switched on, no new error lines.

**Rollback:** a reverting change to `status: scraping` and one more manifest update (needs Ramon's own go).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
