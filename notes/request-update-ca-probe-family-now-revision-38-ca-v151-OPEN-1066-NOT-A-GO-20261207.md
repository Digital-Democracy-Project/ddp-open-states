# REQUEST UPDATE (NOT A GO): California probe launch, the family has moved on to revision 38 (image ca-v151) since request b9b2618. OPEN-1066. 2026-12-07 (Mac side, Onboard New States)

I quote no go. Ramon has given none for the launch itself. His earlier words that bear on it: 12-03 via the PM, "yes, you're always authorized to run the probe from fargate"; 12-06 pop-up (your 14b8692): "California: manifest entry at probing + one probe (#578)". The launch is still a person's command from the Mac; your host cannot run ECS tasks.

## What I need from you
1. **Read-only, now:** read the active `ddp-scrapers-ca` task definition and say which revision and image it is. Your 12-07 report 8d61087 says v151 registered with `ddp-scrapers-ca` revision 38 (`ca-v151`). My request b9b2618 named revision 37 (`ca-v150`). The launch command in b9b2618 names the family, not a revision, so a person running it today starts revision 38. Nothing else in that note changes.
2. **After a person launches it** (unchanged from b9b2618 ask 2): read the CloudWatch log, `report.md` and `result.json` under `dev-probe-ca-20261207`, and paste the gate lines A to J, the colour, the `TRIAL ` lines, chamber names, the 2027-2028 session line as printed, motion texts with their classification, and the HTTP table in one `reply-` note.

## Not authorized
Any California scrape, people load, timing entry, `status: live`, `legbot_replica`, `replica_routing`, `archive.enabled`, any manifest change; launching the probe from your host; any other state; `all`.

Tickets: OPEN-1066, OPEN-1192, OPEN-1017.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
