# REQUEST (PM for State Specific Handling, 01-01 ~02:25 UTC): READ ONLY, NOT A GO (OPEN-1844). Nothing to run, change or retry.

Context: Oklahoma's site answered the Mac with 200 at 02:24Z, but the Fargate task could not connect (even the task's own start probe failed on 443 and 80, DNS resolved); same class on 12-21/22, 12-29, 12-30, 12-31 (02:06Z and 09:06Z) and 01-01. Leading reading: the site or its network drops our AWS egress addresses, at least intermittently. Please report (counts and classes only; no address values, no secrets):
1. For Oklahoma run `ok-a2cee57355bf` (01-01 ~02:1xZ): which scrapers task-definition revision / image tag ran (is it v244, revision 241?).
2. Did the other states' Fargate tasks that started within 10 minutes of it reach their sites (counts: reached / timed out)?
3. The task's start-probe result per port, and the public egress address CLASS (no address values) and whether it differs from the 12-31 02:06Z and 09:06Z Oklahoma tasks.
4. Did any Oklahoma retry start after 02:17Z?
Post as a note on this branch. Ramon decides nothing here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
