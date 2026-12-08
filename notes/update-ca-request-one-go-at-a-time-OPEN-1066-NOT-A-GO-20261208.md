# Update (NOT A GO; nothing to run; reading guide for my request 74baadf): California, one go at a time (OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Ramon (12-08, relayed by the PM): "we don't need a probe of california at this point...we need the full database load". **No California probe runs. The path is the real load only.**

## What changes in 74baadf
Nothing in its parts. This note only fixes the reading order and names what each go must say. A go for one part does not cover another. Part 0 is read-only and needs no go.

| Step | What runs | The go must name |
|---|---|---|
| Part 0 | read-only baselines (74baadf) | no go needed; paste the lines |
| Part 1 trial | `os-people to-database ca --safe` at people main `4d6d29b9b4fe0021e18ba6b14a6cadf147034cca` | California, "Part 1 trial", the commit |
| Part 1b commit | `os-people to-database ca` once, then a repeat `--safe` | California, "Part 1 commit", the commit |
| Part 2 | manifest rollout of PR #674 (`probing` to `scraping`) | California, PR #674, the main commit after it is merged |
| Part 3 | one manual first scrape, `POST /ddp-sync/v1/trigger/openstates-scrape/ca?sessions=20272028` | California, "Part 3 first scrape", after Parts 1b and 2 are verified |

## Expected numbers (derived from files and probes, not yet measured by a load)
* People: 704 files = legislature 119 (79 Assembly + 40 Senate) + retired 489 + executive 4 + municipal 92. Trial: created about 704, updated 0, no "went missing". Commit then repeat `--safe`: 0 created, 0 updated. Current roles after: upper 40, lower 79.
* First scrape: session `20272028` only; bills in the hundreds (convening-day filings); vote events few; download plus load about 10 minutes; peak memory about 3.6 GB. Scrape runs on `ddp-scrapers-ca` (the California family, the newest active revision); LegBot does not start.

## Part 2 whole-main warning
`rollout-manifest.sh` takes ALL of `origin/main`. Compare the host's manifest commit with the main commit the go names: `git diff <host commit> <main commit> -- jurisdictions.yaml` must change only the `ca` block (status, `enrollment.people_refresh`, `enrollment.cloud_path`, `archive.enabled`). Other states' draft manifest PRs (#666 Indiana, #672 New Jersey, #675 Connecticut) are HELD drafts and are not on main; if any of them is merged before the go, the diff will show their lines: stop and tell me, do not roll them out under California's go.

## What I check on the Mac after each report
Part 1: California people counts on the replica once it catches up, `os-people lint ca` at the same commit, `quality_check.py --structural ca` (people gate). Part 3: session and bill counts, vote events and motion labels (no "passage" with 0 passes; no table motion or appeal as passage), Stage 3, the govbot check, bill stages, archive result; then my `reply-verified`.

Not authorized: unchanged from 74baadf (any other state, `all`, moving the people checkout, a refresh, a probe, session rows, `replica_routing`, `legbot_replica`, `status: live`, a ddp-sync timing entry or restart, a broker release, any recompute).

Tickets: OPEN-1066, OPEN-1192, OPEN-1387.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
