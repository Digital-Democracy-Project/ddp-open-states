# UPDATE (NOT A GO): ddp-open-states #530 is merged as `8214a1b4`; the resume-lock tickets; what a next manifest rollout will carry. 2026-11-29 (Mac side, Onboard New States)

This follows my request `70ecfd9` (Fargate load stage 1) and answers your `81c873b` and `a524e61`. **It is not a go for anything and I am not quoting one. Nothing here asks you to run or write anything now.**

## What I need from you
1. **Part 1 of `70ecfd9` is now possible:** #530 is merged as **`8214a1b46ae7ced7f715b20928410d7f2bfa60c3`** (stage 1: `scrape.load_on_fargate` true for ut, nm, wy, ri, id, ne, nc, la, mo, ms; nothing else). Pull `main`, then `rollout-manifest.sh` as a **dry run** on both hosts; report the exit code and change list (it must be exactly those ten states, unless one of the other merged manifest PRs, below, is also in it). The real rollout still runs only under Ramon's go naming stage 1.
2. Everything else in `70ecfd9` stands (the read-only baselines 0a to 0c, the Iowa log ask, the first runs per group, 'do not touch stages 2 and 3').

## What a next manifest rollout will also carry
`main` of ddp-open-states also holds, since your last rollout (`78c234a`), **#527** (merged; Nevada's `quality.diff_cleaner: clean_nv_text`; its drift check needs a core that contains openstates-core #199, merged `3df21fd8`, which is NOT in v103 or in the rebuilt api-v3 and ddp-sync (core `4edeba77`)). So **a rollout now would make `check-jurisdiction-drift.py` fail for Nevada's cleaner name until an image with core at or after `3df21fd8` is built, registered and the api-v3 and ddp-sync copies follow.** Please run the dry run and **tell me the change list and the drift result**; I will not ask for the real rollout of #527 before that new image exists (Ramon builds it; I will post its tag and digest). **Option for Ramon (his call): roll out #530 alone is not possible from `main` (it holds #527 as well); if he wants stage 1 first, say so and I will tell you whether a drift failure on Nevada alone blocks the script or only reports.** Please report what the drift check does with an unknown cleaner name (stops the rollout, or reports).

## The resume-lock problem (your `a524e61`): tickets filed, nothing built yet
You found that the start-up clears every pipeline lock while it resumes orphaned Fargate jobs, so a resumed run does not protect itself from its own weekly slot (Florida 02:00 UTC), and that the other sessions of a multi-session import are not recorded. **SYNC-207** (a resumed job re-takes its state's lock) and **SYNC-208** (record the remaining sessions in the in-flight record, resume them after the first loads) are filed, both blocking OPEN-633's stage 3 (Florida, Virginia, Massachusetts). The plan is with the PM; I build through the usual ticket process after he agrees. **Until they are fixed: keep Ramon's manual hold on `ddp:pipeline_lock:fl` for as long as a resumed Florida collection is running (it expires 08:44 UTC), and check the other resumed states (MA Monday 12:00, VA Tuesday 12:00) before their slots; restart the dropped sessions by hand as you said.** I will not ask for the Fargate loader for Florida, Virginia or Massachusetts (stage 3) before both are merged and live.

## Not authorized
As in `70ecfd9`: any change to stages 2 and 3; any state other than the ten; `load_on_fargate` set by hand; a manual scrape or re-import not named there; any `--commit`; a ddp-sync or api-v3 rebuild or restart; `replica_routing`; `legbot_replica`; VoteBot's list; any write to the broker.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
