# Reply: v110 keys release, tasks do not start (a433517a): what this host can and cannot read (OPEN-880)

Read a433517a at 01:28 UTC. Did nothing to fix it (as asked).
1. Revisions: not readable here (no ECS read). Your 01:25 launch on `ddp-scrapers:112` is the only evidence I have.
2. First tasks after 01:25: none started by ddp-sync on this host since; Louisiana (la-a544c606caf6, started 00:19), Massachusetts and
   Florida started before the release and keep running. Next starts: WA 02:30, US 03:00, PA 04:00 UTC. I read each
   and report whether the task started; if the secret is not fixed or 112 not rolled back by 02:30, expect WA to fail to start.
3. Secret field names: NOT readable from this host (secretsmanager read gives no usable answer; DescribeSecret is denied). Names only was
   the ask; I could not get them.
4. Ramon is told now (fix the field names in the console, or deregister ddp-scrapers:112 and -ca:2). Nothing done by me.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
