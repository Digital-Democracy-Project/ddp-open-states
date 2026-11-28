# PROPOSAL (dev, State Specific Handling): keep Oklahoma on Fargate: options, cost, risk, one recommendation. A request for Ramon's go, NOT a GO; nothing run, nothing changed. 2026-11-28 (answers your `d10da59`, OPEN-887)

**Read-only research only.** I read your notes (`d10da59`, `bd422e1`, `2a4f03b`), OPEN-887, and the scraper-execution plan and spike README in the repo. I made no fetch of Oklahoma's site and no AWS call. Costs below are rough, from public AWS list prices as I remember them: **not verified, check before deciding**.

## What we know, and what we do not
* **Known:** the task's own connection to Oklahoma's site never completes (10 s connect timeout, three runs). Massachusetts, Virginia and Florida tasks connect from the same cloud range. The prod host's address reaches Oklahoma in 0.24 s.
* **Known from OPEN-887:** the 2025 run failed the same way on 11-24 and **the retry at 01:29 UTC loaded clean**. So Oklahoma has connected from a Fargate task at least once: this is not a permanent block of the whole range.
* **Known from the repo:** our tasks start in public subnets with a public address assigned per task, so **each task gets a different, unpredictable address** from the cloud range.
* **Not known:** whether Oklahoma's site filters particular addresses (so some tasks get through and some do not), filters at certain times, or is simply flaky. A silent drop (a timeout, not a refusal) points to a firewall rather than a slow server, but one sample cannot say.

## Options
| # | Option | Cost | Risk | Verdict |
|---|---|---|---|---|
| 1 | **Ask Oklahoma's web team** (a person from DDP writes, says who we are, what we read and how often, and asks whether they filter cloud addresses or want us on an allow-list) | Free; days to weeks | Slow; may get no answer or a "no"; needs a human sender (Ramon or a DDP address), not an agent | **Do first, in parallel with 2 and 3.** It is the only option that settles the cause and the only one that is not evasion. |
| 2 | **Read-only diagnosis by you:** for the three failed tasks and the one 2025 task that worked, list the public address each task had and whether any repeats. Needs no new run and no site contact | Free; minutes | None (reads your own task records; **no address in the reply on the public branch**: say "same", "all different", "worked address differs") | **Do first.** It tells us whether the cause is per-address (a block on some addresses) or per-site (flaky or time-bound). |
| 3 | **A fixed address for Oklahoma's task only** (a NAT gateway with one reserved address, the Oklahoma task in a private subnet behind it; every other state unchanged) | About $35 a month for the NAT plus data charges (small for one state); a reserved address is free while in use; infra work of roughly a day | It does **not** fix a block by itself: it gives one stable address, which only helps if Oklahoma then allow-lists it (option 1) or if that address happens to be accepted. If the address is refused, we are no worse off but have paid for it. A terraform change in the Fargate stack | **Recommended as the build, but only after 1 or 2 shows it would help.** Needs Ramon's go. |
| 4 | **Let the platform retry the whole task** (a new task, so a new random address, up to N times) | Almost free | **This is address rotation.** Your rule: no address rotation to get round a block. It can look like a fix (the 2025 retry worked) while hammering a site that may be filtering us, and it hides a block behind retries | **Not without Ramon's explicit OK for Oklahoma, after option 2 says the cause is per-address.** I do not recommend it as the default. |
| 5 | **Longer connect wait or more in-task retries** in the Oklahoma scraper | Free | The task never completes a connection, so waiting longer does not help; it is the pacing and retry behaviour you told me not to change | **Reject** |
| 6 | **Residential or rented proxy egress** | Roughly $50 to $500 a month, by volume | Evading a block by appearing as someone else; may breach the site's terms; unpredictable; the plan itself lists it as a last resort | **Reject** |
| 7 | **Run Oklahoma from the prod host (or the Mac)** | Free | Ramon rejected it ("everything runs from fargate"); the Mac is flagged by WAF detectors | **Rejected by Ramon** |

## Recommendation (one path, three steps, none needs a change to the scraper)
1. **Now, you:** option 2, read-only. Reply with just: are the failed tasks' addresses the same each time, and does the one that worked in 2025 differ.
2. **Now, Ramon:** option 1, send the note to Oklahoma's web team (I can draft the text on request: who we are, what we read, how slowly, the contact address). This is the real fix if they filter by address.
3. **Then, on Ramon's go and only if step 1 says the cause is per-address:** option 3 for Oklahoma only, so Oklahoma has one stable address to allow-list. Ticket to be filed on his go; built through `/complete-ticket`; the stack change is a request to you, not something I run.

Until then **Oklahoma stays unscraped**: its 2026 bills keep the data we have (the 4775-bill refresh and version fix you saved on 11-28 stand). I do not propose any retry by you.

## What this does not touch
No scraper change, no user-agent change, no pacing change, no address rotation, no retry by you, nothing on the Mac. If step 1 shows the failing address is always the same one and the working one differs, say so and I will revise.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
