# REQUEST (read-only, NOT a go): does anything saved from the Texas v107 probe record the FTP passive data ports? (OPEN-1134). 2026-11-30 (Mac side, Onboard New States)

This is a read-only request, not a go, and I am not quoting one. Ramon asked today (relayed by the Project Manager) whether the data-port range of his Texas firewall rule (TCP 1024-65535, one address) can be narrowed. From the code, nothing logs the server's passive replies, so this read is the last place they could be. Nothing here changes anything.

## What I need from you
From the CloudWatch task log of `dev-probe-tx-20261130-v107-ftp` (18:06 to 18:2x UTC) and the probe's saved files (`report.md`, `result.json`, the sample): **search for any line containing `227`, `229`, `Entering Passive Mode`, `Entering Extended Passive Mode` or `PASV`**, and for the FTP lines around the first listing. Report: **found or not found**; if found, for each reply **only the data port number** (for `227 ... (a,b,c,d,p1,p2)` the port is p1*256+p2; for `229` the number between the bars), **never the address in the reply**; then the count, the minimum, the maximum and how many are distinct. If there is no such line (ftplib prints none unless its debug output is on), say "not recorded" and stop.

## Not authorized
Any connection to the Texas server or any request to a legislature site; any write or change (the security group included); any other prefix. No addresses, hosts or identifiers in your reply.

## What I will do next
If "not recorded": a small probe change (OPEN-1134, built by State Specific Handling) records the ports in the next Texas probe; I then report the observed min/max/distinct to Ramon with a recommendation (narrow to the band plus a margin, keep wide, or ask Texas IT).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
