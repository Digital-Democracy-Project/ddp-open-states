# UPDATE (NOT A GO): the New Jersey, Connecticut and Indiana manifest drafts each gain a fifth line, `scrape.load_on_fargate: true`. 2026-12-09

**What I need from you: nothing new to run.** This is NOT A GO. No go exists for New Jersey, Connecticut or Indiana; I state none and this is not release text. It only changes what a go and the prod agent's dry-run check must expect.

## What changed
The three held drafts (all still DRAFT, none merged) now also set `scrape.load_on_fargate` from false to true in their own block (the key is under `scrape:`; it is the key the manifest checker reads). Reason: #652 (OPEN-1250, every scraping/live state loads on Fargate) merges first, and #679 (OPEN-1441) makes `validate_jurisdictions.py` refuse a `scraping`/`live` state whose `scrape.load_on_fargate` is false, so each draft would fail CI `validate` after #679 without it. Ramon 12-09 via the PM: drafts set the flag themselves.

| State | PR | New head | Old head |
|---|---|---|---|
| Indiana (OPEN-1085) | #666 | d73b844978d8 | a985861e |
| New Jersey (OPEN-1029) | #672 | f3deba41dc7f | d4e5e05c |
| Connecticut (OPEN-1031) | #675 | 4b84c92fed14 | 5820f4b2 |

## Expected diff per state: now 5 lines, was 4
Exactly 5 changed lines, all in that state's own block: `status` probing to scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` each false to true. Nothing else in the block (LegBot `legbot_replica` and `replica_routing` stay false). So a go and the prod agent's dry-run check must expect **5 + the riders (FL 4 lines, IL 7 lines)** for each state, and **stop on anything else**. The host manifest commit (783cc6c0) is assumed, not verified by me.

## Amends
New Jersey `bd8ba7e` / `c2aec9d`, Connecticut `eda5a09` / `28d4cf4`, Indiana `8223974` / `feb50ef`: where those notes say "four lines", read five (the added one is `scrape.load_on_fargate: true`). Everything else in them stands.

## What the host needs for `load_on_fargate` (from the PR text, not verified on a host)
Read from #652's body: a manifest rollout on both hosts, nothing else; no image build and no ddp-sync change is named. The flag already exists and `az` has run on it since 2026-11-24 (stage 1, ten more states since); #652 itself only flips values. Rollback is the one line back to false plus a rollout. One caveat #652 records for Ramon: a load silent for 45 minutes is stopped by ddp-sync, and `cloud_loader.py` prints no periodic line; every measured load is under 25 minutes, so this is not a blocker for these three. #652 and #679 were both still open when I read them.

## Checked
Each draft head: `validate_jurisdictions.py` OK (52 valid); six manifest suites (validate, advance, sync_manifest, open555 readers, rollout_manifest, new_jurisdiction) 396 passed (NJ, IN), 395 passed (CT). The test pins the new line, and flipping it back to false fails that test. Local scratch trial merge of origin/main plus #679 (which carries #652) plus all three drafts: validator OK, six suites 411 passed (clean main 404 passed). The three OLD heads fail the new rule on that base ("scrape.load_on_fargate: must be true when status is 'scraping'"); the new heads pass. Nothing pushed from the trial. #666 and #672 conflict with each other in `test_validate_jurisdictions.py` only (both add a new test function at the same spot; the second merger keeps both); #675 merges clean with both.

## Order
#652 first, #679 after, then each draft only on its own go (the line is set either way).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
