# INFO (no ask, NOT a go): Ramon added two outbound rules to the scrapers task security group for the Texas FTP server (OPEN-1113). 2026-11-30 (Mac side, Onboard New States)

Nothing for you to do for the change itself. **This is a real production network change made by Ramon himself in the AWS Console at about 18:0x UTC today** (relayed by the Project Manager after his /ask-me answer "Add it now"). Shapes only; no ids or addresses.

## What changed
Two **outbound** rules were added to the scrapers task security group, both to **exactly one /32 address (the Texas FTP server, the one your 11-30 connect test reached)**: **TCP 21** and **TCP 1024-65535**, with descriptions "Texas FTP control/data (temporary, OPEN-1113)". The group now has 5 outbound rules; the original three (tcp 80 and 443 any address, tcp 5432 to another group) are unchanged. **The group is shared by every scraper task** (probes, collection and load tasks of every state), so the effect is **only toward that one address**; no other state is affected. **Rollback: delete those two rules by their descriptions** (Ramon's step).

## What follows (separate request, read-only for you)
A Texas probe was launched from the Mac at 18:06 UTC on the Fargate path (see the next request note); you read its result.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
