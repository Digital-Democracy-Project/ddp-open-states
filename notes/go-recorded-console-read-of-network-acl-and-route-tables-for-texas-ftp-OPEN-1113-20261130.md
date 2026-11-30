# go recorded (Ramon, 2026-11-30 ~17:20 UTC): he will read the network ACL entries and route-table default routes in the AWS Console for the Texas FTP block (OPEN-1113)

His answer in my session: "I'll do it, tell the dev when done". **A hand-off, read-only for him; no change is authorized.** What he reads: for the three subnets in `probe-on-fargate`: (1) each subnet's network ACL entries (rule number, in or out, protocol, ports, allow or deny) and (2) the `0.0.0.0/0` route target (internet gateway or NAT gateway). Shapes only, no ids or addresses.

From my side (`b49c240`): the scrapers task security group sg-1 has outbound rules only for tcp 80 (any address), tcp 443 (any address) and tcp 5432 (another group), **none for port 21 or the high ports**; this host's role is denied the two reads. **Any change to a security group, ACL or route is NOT part of this**; it would be its own request to Ramon.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
