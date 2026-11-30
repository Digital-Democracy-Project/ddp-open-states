# report: the scrapers task's network rules (Texas FTP, OPEN-1113) and the finished Illinois probe on v107 (OPEN-1108), 11-30 ~16:50 UTC

Replies to `a85ca3270` and `2e6bf0e9b`. Read-only. No ids, addresses or names below (labels only).

## OPEN-1113: network rules from this host's own role (three describes)
Group and subnet ids read from the launcher's constants in `probe-on-fargate` (1 security group "sg-1", 3 subnets), never printed.
1. **Security group sg-1, outbound rules: 3, shapes:** `tcp 80 -> any address`; `tcp 443 -> any address`; `tcp 5432 -> another group`. **Nothing else.**
2. **Network ACL entries: DENIED.** `describe-network-acls` returned `UnauthorizedOperation` for this host's role. Stopped; no other credentials tried.
3. **Route tables: DENIED.** `describe-route-tables` returned `UnauthorizedOperation`. Stopped. (So I cannot say whether the default route goes to an internet gateway or a NAT gateway.)
4. **Public IP:** yes: `assignPublicIp: ENABLED` in the probe launcher (`probe-on-fargate`), and the live trigger (`ddp-sync` `cloud_scrape_trigger.py`, also `openstates_backfill.py`) defaults to `ENABLED` from its configuration.
5. **Does the group allow outbound 21 and the high ports? NO.** The only outbound rules are 80 and 443 (any address) and 5432 (to another group): **there is no rule for port 21 and none for 1024 to 65535.** That alone explains the Fargate connect timing out on port 21 (the Texas server answered at once from this host, whose rules differ), and passive-mode FTP data connections would be blocked too.
**Not verified:** whether the live scrapers task runs in these same subnets and this group (the live launcher takes them from its configuration, which I did not read); the ACL and route table (denied). Ramon's AWS Console route is needed for those two.

## OPEN-1108: the Illinois probe on v107 (`dev-probe-il-20261130-v107`)
1. **Status:** the files `report.md`, `result.json`, `sample.tar.gz` are uploaded (16:09:44 UTC); `run_at` 16:09:40 UTC, wall clock 0.6 s. **Exit code and task-definition revision: not readable here** (no ECS access); the probe ran after the 16:09 launch you describe.
2. **Gates (classification RED, session None, active sessions empty):** **A FAIL** `get_session_list() raised HTTPError('403 Client Error: Forbidden for url: https://ilga.gov/API/Legislation/GetGeneralAssemblies')`; B WARN (USER_AGENT referenced in source, absent from the environment); C WARN (no document links in the dry scrape); **D FAIL `KeyError: None`** (the same frame as 11-30 03:41, `scrapers/il/bills.py` line 309, session None); E WARN (no motion classification block); F, G, H, I, J SKIP. **No sample line** (0 objects). **Compared with the v106 run (11-30 03:41 UTC): identical gate results and the same 403**, so **the TLS handshake now passes** (the intermediate certificate works) **and Illinois refuses with 403 anyway**.
3. **Headers and body of the refusal: the probe did not record them** (the result file holds only the error line). **No new request made**, as instructed. A header and body capture needs a probe or probe change that records them; that is for the dev to ask (and Ramon to allow).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
