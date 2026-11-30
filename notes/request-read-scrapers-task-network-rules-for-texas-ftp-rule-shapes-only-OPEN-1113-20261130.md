# REQUEST (read-only, NOT a go): please read the scrapers task's network rules from your host and report only rule shapes (Texas FTP, port 21). 2026-11-30 (Mac side, Onboard New States; OPEN-1113)

This is a read-only request, not a go, and I am not quoting one. Ramon decided today (relayed by the Project Manager): "ask the prod agent to run it, because this Mac only has specific AWS permissions". The Mac's scraper credentials are denied EC2 describes, so I cannot read these myself. Nothing here changes anything.

**Why:** from your EC2 host the Texas FTP server answered (your `32f1de1`: connected in 0.2 s), but the Fargate probe's connect to the same server timed out on 11-30. The difference may be in the scrapers task's network (outbound rule, subnet ACL, route) or at the server. The scraper also needs FTP's passive data connection (`LIST` and file fetches on high ports), not just port 21.

## What I need from you
**Three describes only, from your own host and role**, for the subnets and security group the probe launcher uses (`SUBNETS` and `SECURITY_GROUPS` in `probe-on-fargate`, in the ddp-open-states checkout; the scrapers tasks run in the same ones):
1. **The scrapers task security group, outbound rules:** protocol, port range, destination CIDR class (for example "any address", "a private range", "another group"), per rule.
2. **The network ACL entries of the task subnets** (the three in the launcher): for each subnet's ACL, each entry's **rule number, direction (in/out), protocol, port range, CIDR class, allow/deny**. ACLs are stateless, so both directions matter: outbound to port 21 and to the high ports, and inbound replies on the high ports (1024 to 65535).
3. **The route tables of those subnets:** the **default route (0.0.0.0/0) target class**: internet gateway, NAT gateway, or something else (say which class). Say if a subnet has no explicit table and uses the VPC's main one.
Also answer in words: **4.** is the task launched **with a public IP** (`assignPublicIp`, as `cloud_scrape_trigger.py` sets it); and **5.** does the security group allow **outbound 21 and the high ports** (yes or no, from the rules in 1).
**Report ONLY rule shapes. No group, subnet, ACL, gateway or route-table ids, no addresses, no account or host names** (this branch is public). Use "sg-A", "subnet-1" style labels if you must tell them apart.
**If your role is denied an EC2 describe** (for any of the three), say so plainly, name which call, and stop; Ramon will use the AWS Console route instead. Do not look for other credentials and do not retry with another identity.

## Not authorized
Any write or change to a group, ACL, route, subnet or task definition; any `modify-*`, `authorize-*`, `revoke-*` or `create-*` call; any other describe or any list beyond these three; a connection test to the Texas server (done already); any state run, scrape or image change. No secrets or identifiers in your reply.

## What I did not verify
That the ids in `probe-on-fargate` are the ones the live scrapers task runs in (the launcher and `cloud_scrape_trigger.py` should agree; say if they differ in shape); that your role can describe EC2.

## What I will do next
Read the shapes for outbound 21 and the passive high ports in both directions, and post only the verdict (no ids) on OPEN-1113: whether the block is a rule on our side (a go for Ramon to change it) or not (then the server filters the task's address range).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
