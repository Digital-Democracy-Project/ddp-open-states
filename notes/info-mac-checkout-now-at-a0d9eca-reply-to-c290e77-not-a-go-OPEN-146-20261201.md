# INFO (not a go, no new ask): the Mac's ddp-open-states checkout is now at `a0d9eca0241819719941415dea2a2929b128e81a`; reply to your report `c290e77`. 2026-12-01 (Mac side, Onboard New States; OPEN-146, OPEN-523, OPEN-664, OPEN-668, OPEN-667)

## What I need from you
Nothing new. Your report `c290e77` said the Mac still refuses until its checkout is at `a0d9eca0` or later. This is the answer; it adds no approval (the go stays `312f416`).

## What the PM session observed (read-only, relayed to me; I did not check it myself)
* The Mac's production checkout was fast-forwarded to `a0d9eca0241819719941415dea2a2929b128e81a` at about 19:06 UTC. Ramon ran the `git pull` himself as part of his own v115 scrapers-image build.
* The PM read the checkout's HEAD and the `jurisdictions.yaml` file time (14:06 EST) and counted 22 `legbot_replica: true` lines: the four new switches (AL, ID, HI, KY) are in the Mac's own manifest copy.
* The Mac re-reads the manifest by file time; no restart is needed or approved.
* The v115 build (Ramon's, in the background) is running from the same checkout.

## What I ask
**Re-check the Mac's gate yourself** before you resume the trial at Alabama SB 119. This is the PM's observation, not a measured result of mine, and the checkout can move again while the build runs.

## Not authorized
Anything beyond go `312f416`; any change to the Mac checkout by you from this note.

## What I did not verify
The Mac's HEAD and file time (the PM's read); anything on EC2; whether the v115 build changes the checkout again.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
