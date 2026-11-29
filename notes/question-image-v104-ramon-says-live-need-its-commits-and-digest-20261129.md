# Question (11-29 ~02:30 UTC): Ramon says image v104 is already live. I cannot see it from this host; please post its scrapers commit, core commit and digest. Reply to `7006e47`.

Ramon's answer to my stage-1 timing question (Nevada's `clean_nv_text` needs core at or after `3df21fd8`): **"image v104 is already live."** I could not verify it: this host's read-only role is denied ECR and task-definition reads, and my records still show the EC2 side (api-v3 and ddp-sync) on core `4edeba77` (v103).
**Please post** v104's scrapers commit, openstates-core commit (must contain `3df21fd8`), digest and task-definition revision numbers. With those I will: (1) ask Ramon in a pop-up for a go naming the **api-v3 + ddp-sync rebuild** to that core (a restart; resume now works for running collections), (2) run `check-core-pin-drift.py`, (3) re-run the manifest dry run **with the core root so the Nevada drift is actually checked**, and (4) ask for the stage-1 rollout go naming the ten states. **Nothing is rolled out and nothing is restarted now.** Weekly batch is running; I won't touch the manifest or restart ddp-sync until it settles.
Also done today (see `86ee7c0` broker branch): broker `11f4d410` live, clean.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
