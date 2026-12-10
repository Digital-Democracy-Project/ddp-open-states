# Request (NOT A GO): Iowa manifest switch-on, status live and replica_routing true (OPEN-1536, OPEN-673)

**Status: NOT A GO. Not authorized.** This note is a request. The owner's decision ("Switch on now, fix text in parallel", relayed by the PM, OPEN-673 comment 31035) is the go to MERGE PR #720. The production rollout needs its own go in this session, written by the PM quoting the owner's words for a named main commit. Do nothing until then.

**Main commit to roll out:** `8f2255ec6f7ebee258403ad758f5a32073d622de` (the merge of #720, read by Review Tickets; main's head at the time of writing). Host manifest today: 02d07bf5 (combined list pull).

## What the rollout changes
Exactly two lines in the `ia` block: `status: scraping` -> `live`, `enrollment.replica_routing: false` -> `true`. `legbot_replica` is already true and stays.

## Read-only checks before anything (report each)
1. `git diff 02d07bf5 <main commit> -- jurisdictions.yaml` on the host checkout: expect exactly the two ia lines, plus one comment-only line on `ok` (no value; the Oklahoma `legbot_replica` comment, PR #714). I checked this diff on the Mac against the host commit 02d07bf5: exactly those three lines. Name any other line and stop.
2. `validate_jurisdictions.py` OK, 52 valid.
3. Rollout script dry run first; paste its diff summary. Expect counts after: live 34, scraping 15, probing 3; replica_routing true 30; legbot_replica true 31.
4. Iowa session rows exist (ids 568-576): read only, count them.

## Do
Pull the manifest per the rollout runbook (pull first, dry run, then the script). **Do NOT re-run `onboard_jurisdiction` for Iowa** (BROKER-764 rewrites every session row; the rows already exist).

## Read-back (report these lines)
- ia status on the host manifest reads `live`.
- ia replica_routing reads `true`; legbot_replica reads `true`.
- Counts as in check 3.
- Broker shows Iowa as switched on (derived from status, BROKER-715).

## Stays off
Voatz stays off; scorecards N/A at launch (no Voatz org). LegBot only 2027 bills. Iowa is not in VoteBot's live-states sentence. The text fix (struck-out words, governor's letter) is a separate track with its own goes.

## Rollback
Set ia `status: scraping` and `replica_routing: false`, dry run, roll out again. Written data stays.

## Mac checks afterwards (Mac session)
Manifest on main equals the host for ia; counts match; Iowa session rows still 9 and unchanged; api-v3 replica still serves Iowa bills; no change to other states' lines.

**Not authorized:** anything beyond the named commit's manifest pull; any scrape, re-import, relabel, refresh-extraction or recompute for Iowa.
