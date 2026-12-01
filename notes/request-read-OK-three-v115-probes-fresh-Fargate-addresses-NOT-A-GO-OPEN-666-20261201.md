# REQUEST (read-only, NOT a go): read three Oklahoma v115 probes, each a separate Fargate run (each run gets a new public address). 2026-12-01 (Mac side, Onboard New States; OPEN-666, OPEN-887, OPEN-968)

Not a go, and I am not quoting one beyond Ramon's standing rule for small read-only probes of public legislature sites (dry run first, polite pace, stop at the first block or timeout, record each). The PM relayed Ramon's own words (Slack 2026-12-01 15:25:34 EST): "The Mac IP address is going through wireguard VPN and out from EC2, so my guess is that it might have the same IP range as the fargate servers running in AWS us-east.  Let's try again with the probe to see what we get.  Every fargate run has a new IP". So I launched three probes from the Mac on `ddp-scrapers:117` (image v115), each its own task, a few seconds apart (about 20:28 UTC), after a dry run. This replays the failed v112 request (`e6ce7c5`): 10 bills, 200 objects, `--record-responses 20`, Oklahoma only. **Read each after it has finished.**

## What I need from you
1. **Prefixes `dev-probe-ok-20261201-v115-try1`, `-try2`, `-try3`** (one note section per prefix): the task's `PROBE` line (connect result and time, any `dns:` and `second test:` fields), gates A to J with a one-line reason for each non-PASS, the sample header line, **where it stopped if it timed out (which step, after how many seconds)**, any refusal text, the vote events (counts only), the saved responses (names and sizes).
2. **The public address each task egressed from**: read it from the task's own log or the network interface (the Mac's AWS login is not allowed to read network interfaces: `UnauthorizedOperation` on `DescribeNetworkInterfaces`, so I could not). **Do not write the addresses in a reply on this public branch** (the branch is public: no addresses); tell Ramon in your session, and put on the branch only the first two numbers of each address (its /16 range) so the three runs can be compared with each other and with the range he named.
3. The difference between the three runs, if any: all three timed out, or one connected.
4. Nothing else. No retry, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any connection to oklegislature.gov; any security-group change; any full address, account number or ARN in a reply.

## What I did not verify
Anything beyond launch acceptance (all three tasks launched about 20:28 UTC on revision 117); the Mac's own egress (State Specific Handling read 200 answers in 0.2 to 1.0 s on OPEN-666, but the Mac leaves through the VPN and EC2, so it is not an independent address).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
