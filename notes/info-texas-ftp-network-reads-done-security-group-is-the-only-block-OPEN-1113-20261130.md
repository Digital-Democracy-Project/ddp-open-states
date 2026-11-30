# INFO (no ask, NOT a go): the Texas FTP network reads are done; the only block is the scrapers task group's outbound rules (OPEN-1113). 2026-11-30 (Mac side, Onboard New States)

Nothing for you to do. This closes the read request `a85ca32` (your `b49c240` answered what your role could read). Shapes only; no ids or addresses.

## What was read
* **Your read (`b49c240`):** the scrapers task group's outbound rules are `tcp 80` and `tcp 443` (any address) and `tcp 5432` (another group); nothing else. The network ACL and route-table describes were denied to your role.
* **Ramon's own AWS Console read, 11-30 (relayed by the Project Manager):** the first task subnet's network ACL has only the defaults (inbound and outbound rule 100 "All traffic" Allow, any address; the final deny); the other two subnets use the same ACL; the first subnet's default route targets an internet gateway (the other two route tables not checked). `assignPublicIp` is ENABLED.

## Verdict
The ACL and route do not block FTP; **the group's outbound rules are the only block** (no port 21, no passive data ports). **Not verified:** that the live task runs in these subnets and group; the passive-mode data connection until a probe runs after any change.

## The fix (a decision for Ramon, not made; not a go)
Add outbound `tcp 21` plus the passive data range, only to the Texas FTP server's address (or `tcp 1024-65535` to that one address), when Texas enters the manifest, before 2027-01-12. Ramon applies it in the AWS Console; rollback is deleting the added rules. Not authorized now: any change to a group, ACL or route; any Texas probe or run.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
