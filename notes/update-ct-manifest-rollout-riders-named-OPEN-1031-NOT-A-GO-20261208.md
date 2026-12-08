# UPDATE (NOT A GO): Connecticut manifest rollout, the riders are named in the go, no cherry-pick PR (OPEN-1031). Updates eda5a09. 2026-12-08, Onboard New States via the PM

**This is an update, not a go.** It changes nothing that runs. The held request (`request-ct-manifest-rollout-OPEN-1031-NOT-A-GO-20261208`, eda5a09) stands as written; this note only adds what the future go must say.

## What I need from you
Nothing new to run. This only changes what the future go must say. Part 0 of the held request is still the only thing that runs now (read-only), with the two additions under "Part 0 additions" below.

## Ramon's decision (as relayed by the PM session, 12-08; a decision, NOT a go)
Ramon's /ask-me answer, as relayed by the PM session: **"Name them in the go (Recommended)"**. So:
* The future go note for the Connecticut manifest rollout must name **the exact riders and the main commit** (the riders are the non-Connecticut lines a whole-main rollout carries, listed below).
* **No cherry-pick or manifest-only PR will be made** (this answers the "Alternative for Ramon" in eda5a09).
* The rollout stays **held** until the PR (#675) is merged AND a go quoting Ramon names the state, the main commit AND the riders.

## The riders as they stand now (12-08, re-verified)
* Host manifest commit used: **`783cc6c06915b1b16679f0cfe07caf9b031ddf30`**, the one the newest settings-release report names (`report-wi-settings-released-and-first-scrape-started-OPEN-1025-20261208`, Wisconsin; no later release report exists on this branch). If the host has moved, the list is shorter.
* ddp-open-states `origin/main` today = `a4819b5` (merge of #676). Computed read-only in a scratch worktree: `git diff 783cc6c0 origin/main -- jurisdictions.yaml` is **11 added lines, two states, nothing else** (`git log 783cc6c0..origin/main -- jurisdictions.yaml` shows only the two commits behind these PRs, 24c8b11 and 76d7b27). No other merged-since manifest change exists.
1. **Florida `fl`, #664** "fl: accept three unmatched roll-call names (Robinson, Alvarez, Holley) (OPEN-1405)", merge commit `eb28f440c6934fedf4dfee9016b343ed357d9a13`: `quality.accepted_unmatched_voters:` with three list entries (Robinson, Alvarez, Holley), 4 lines. Data only: it lists names the Florida vote check accepts as unmatched.
2. **Illinois `il`, #676** "OPEN-1421: weekly LegiScan Illinois dataset fetch before the scrape, one manifest key, runbook request", merge commit `a4819b574353013fec5fe5eb37520c4fe189ceba`: `votes.named_votes_source: legiscan` (1 line in the `il` block) plus a 6-line explanatory comment block in the file header (7 lines in all).

**Dry run must show exactly: the four Connecticut state lines (see held request) + the two named rider groups above (the 4 Florida lines and the 7 Illinois lines), nothing else. Any other line = STOP and report.** If #672/#675 or any other held PR merged first, its lines are in the go or you stop.

### What the Illinois line does on the host once rolled out
Read-only finding from `cloud_collector.py` and RUNBOOK "LegiScan named votes" on main: the key is read only by the ETL (`cloud_collector.py`, `named_votes_source()`), inside the Illinois collection task, which then fetches LegiScan's weekly dataset just before the scrape. The host's copy of `jurisdictions.yaml` is not read by that code, and Illinois is `probing` with no `cloud_path`, no timing and no archive, so **rolled out alone the line does nothing on the host: no fetch, no scrape, no call**. The runbook calls it "Harmless alone: Illinois is not scraped". It would act only if Illinois is later scraped on an image that carries the code. Illinois has no go of its own. The key (`LEGISCAN_API_KEY`) is a task secret on one Illinois collection task family (RUNBOOK steps 1 and 2) and a terms gate (RUNBOOK step 6) applies before any production fetch.

## Part 0 additions (read-only, no go needed)
0g. Say plainly whether `LEGISCAN_API_KEY` exists in Secrets Manager and whether any collection task definition carries it (names only; never print a value).
0h. Confirm in your own words what the Illinois line does on the host once rolled out: expected "nothing on its own"; if you find it does anything by itself (for example a weekly fetch before Illinois's scrape), say so plainly.

## Not authorized (unchanged)
The list in eda5a09 stands unchanged. **The Illinois rider line is NOT a go for Illinois's own scrape, key, task-definition change or archive**, and the Florida rider line is not a go for any Florida step.

## Also recorded: #640
#640 (OPEN-1328, remove `enrollment.replica_routing`): author account **agent-smith-ddp** (the shared account), first commit (580036f1) by **Ramon Perez** (git author), branch `open/remove-replica-routing`, still a DRAFT, **HOLD until BROKER-715 is merged AND released** (companion ddp-infra #624). **Who rebases it is still open** (Ramon's question, not decided); it is out of date against main today.

Tickets: OPEN-1031. Related: OPEN-1405 (#664), OPEN-1421 (#676), OPEN-1328 / BROKER-715.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
