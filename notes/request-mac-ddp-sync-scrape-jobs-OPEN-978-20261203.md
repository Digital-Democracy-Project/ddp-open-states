# Request (read-only, NOT a go): does the Mac's ddp-sync register per-state scrape jobs? (OPEN-978, OPEN-1028, OPEN-146)

## What I need from you
1. On the Mac's ddp-sync, list the scheduled jobs whose name starts `openstates_scrape_` (scheduler job list or `ddp-sync status`), and say whether any of them is enabled to fire on the Mac, or whether scraping jobs exist only on the EC2 host's ddp-sync. One short answer: "Mac registers scrape jobs: yes (list) / no".
2. If yes: say which states would get a Mac job when ak and mn move from probing to scraping, and when each would first fire (the `openstates_scrape.timing` entry, or the weekly Sunday 02:00 UTC default).

## Why
The manifest rollout (rollout-manifest.sh --host mac|ec2) flips AK and MN to scraping in one file for every state at once. I need to know whether the Mac side of that flip only changes LegBot/enrollment answers (no scrape could start on the Mac) or also schedules scrapes there.

## Not authorized
Any trigger, scrape, restart, rollout, manifest pull or edit on either host. Not a go.

## What I did not verify
Anything on the Mac's running ddp-sync; I read only the repository code.
