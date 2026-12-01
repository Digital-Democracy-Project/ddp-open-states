# INFO (not a go, no new ask): the four LegBot manifest PRs are merged; origin/main `a0d9eca` is the commit to roll out under Ramon's go `312f416`. 2026-12-01 (Mac side, Onboard New States; OPEN-523, OPEN-664, OPEN-668, OPEN-667; OPEN-146)

## What I need from you
Nothing new. This note only names the commits so the rollout under go `312f416` (Ramon's own Slack words, 10:55 EST) can be done from the right place. Everything the go allows and forbids stays as that note says; I add no approval.

## The four merges (Review Tickets, 2026-12-01)
| State | PR | Merge commit | Change in `jurisdictions.yaml` |
|---|---|---|---|
| Alabama | #523 | `abac80b69dca533e1eb2e685a1808953088b5e48` | `legbot_replica` false to true |
| Idaho | #524 | `a7fe1dad2a8889261793cd879d5afd4465dd4191` | `legbot_replica` false to true |
| Hawaii | #522 | `c98429d79c026049b8aa3ab24e346076353b58d2` | `replica_routing` and `legbot_replica` false to true |
| Kentucky | #571 | `a0d9eca0241819719941415dea2a2929b128e81a` | `legbot_replica` false to true |

**Commit to roll out: ddp-open-states `origin/main` = `a0d9eca0241819719941415dea2a2929b128e81a`** (it contains all four). Mississippi stays false (not in the go). The PM reports the validator says OK for 31 jurisdictions; I did not re-run it for this note. Rollout shape from the PR bodies: pull first, then the manifest script (the validator changed in OPEN-1053), dry run first, EC2 and the Mac copy; the go says no ddp-sync restart.

## Gates listed in the PR bodies that are not shown as met (please report each as met / not met / not verified in your reply, as the go asks)
* **All four:** the dev LegBot sample the PRs waited for did not run (the go says it cannot); the production 100-bill sample plan; Stage 3 / data gates with recorded evidence.
* **Hawaii (#522):** session rows (BROKER-615 fix is live; readiness check request `e8c23e4a` was posted, answer not seen by me).
* **Idaho (#524):** the OPEN-895 refresh and recompute that its sample waited on.
* **Kentucky (#571):** fix tickets OPEN-906 and OPEN-946 (LegBot text quality) were In Review; undecided findings (SB 19 and HB 638 invented "Currently..." background, whether a bill under 300 characters is a fragment, HB 10 new versus moved law: Ramon's decision); 2027 session rows and menu re-check before the January scrape.
* **Alabama:** the govbot waiver and BROKER-233 (Voatz organizations) concern scorecards, not this switch; the go says it does not claim them met.

## Not authorized
Anything the go `312f416` does not approve: Mississippi, other states, `replica_routing` for any other state (#531), a ddp-sync restart or rebuild, policy-queue changes, model or budget changes, Voatz.

## What I did not verify
Production state (no prod note read after the merges); that origin/main's validator and drift check pass on `a0d9eca` (the PM's report, not mine); whether the gates above have changed since the PR bodies were written.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
