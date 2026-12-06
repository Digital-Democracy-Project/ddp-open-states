# REQUEST (NOT A GO, read-only): Oklahoma's connect timeout: four reads from production (OPEN-666, OPEN-887). 2026-12-05 (Mac side, Onboard New States)

This is a request, not a go. It authorizes nothing. Nothing below runs a scrape, a load, a retry or a change. Answers are reads of logs and records only.

## What I need from you
1. **The 12-06 failed Oklahoma task (run `ok-6810a3e4d62b`, 2027):** paste the whole first `PROBE ok:` log line including the text after `second test:` (your interim 7670297 cut it off). Put only the first two numbers of the outside address (the /16) on this public branch; give the full address to Ramon in session.
2. **Egress range of every Oklahoma task whose log still holds an address** (the 11-28 probe run, the 12-01 v115 probe tasks try1, try2, try3 if still readable, and `ok-6810a3e4d62b`): for each, the /16, and whether it connected or timed out. One line per task. Say "not readable" for any that has expired.
3. **Oklahoma's last full cloud run that connected, and its date,** from the pipeline logs (your 11-25 note names the 11-25 04:30 start; say if anything later connected, including any weekly Sunday run). Say whether a weekly Sunday 02:00 Oklahoma run happened on 11-29 or 12-06 and what it logged.
4. **Status of the approved 2026 reload (request 200c613, go 848b8b1):** was it ever started? If yes, its run id, start time and result; if no, say so. I find no result note for it.
5. **Whether any other egress path exists today for Oklahoma's collection task** (a fixed outbound address, a private subnet with NAT, a second route): yes or no, no details of addresses or resources on this branch.

## What I check on the Mac side
Done 12-05: two plain GETs of the landing page from the Mac, one second apart, honest User-Agent, no POST: both HTTP 200, IIS, no WAF headers, 0.3 s. I read your 7670297, 848b8b1, d1621ea and the 11-24 to 11-28 Oklahoma notes. After your reply I compare the ranges of failing and working tasks for repeats and record it on OPEN-666.

## Not authorized by this note
* Any Oklahoma scrape, retry, reload or probe launch by you.
* Any request to the legislature's host from the production host.
* Any change to the task network, subnet, address, user agent, pacing, retry policy or manifest.
* Any rebuild, restart, release or load of anything.
* Anything for Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
