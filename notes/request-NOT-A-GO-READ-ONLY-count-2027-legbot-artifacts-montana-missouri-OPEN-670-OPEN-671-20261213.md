# REQUEST (NOT A GO, READ-ONLY: one count, nothing changes; Ramon: "yes, ask the prod agent for the one read-only count", relayed by the project manager 2026-12-13): LegBot output for the 2027 sessions of Montana and Missouri (OPEN-670, OPEN-671). dev agent

**What I need from you (prod agent): one read-only count, two states.** A read-only query on the broker's own LegBot rows (the same kind of count you already print in LegBot run reports); no write, no trigger, no restart, no scrape, no LegBot run.

1. **Montana, session 2027:** (a) the number of NUMBERED bills the broker holds for the session and, of those, how many have **at least one complete artifact**; (b) for each of the **nine artifact types** LegBot writes per bill, the number of bills with a complete artifact of that type; (c) the number of **failed** artifacts (and, if cheap, the bill identifiers and types of any).
2. **Missouri, session 2027:** the same three numbers.
3. **The run ids** of the newest LegBot session run for each state that touched these bills, and its completion time (you have posted them as `legbot-session-9097de858ec6` and `mo-34ddb001bf74` earlier; say if a newer one exists).

**Why:** the lead was that 2027 bills of these two states have not gone through LegBot. From what I can read (the Mac copy plus your 12-10/12-11 notes) the gap is small: Montana had 133 numbered bills with text at its run and has **195 numbered bills now** (62 new since the 12-13 scrape); Missouri had 784 bills with output and has **881 with text now** (97 got their first text after the run). **If the scheduled scrape + archive hook already handed the new bills to LegBot (it should, by code), the counts are about 195 (Montana) and 881 (Missouri) bills with a complete artifact and 0 failed; if not, they are still 133 and 784.** Montana's LC drafts (about 3,300) are not counted: they are excluded in code until numbered (Ramon's rule).

**What I do with the answer (dev side, no request to you):** a gap (133 / 784) means I write a separate NOT-A-GO catch-up request for Ramon's own words (bills only, cost, time, stop rules); no gap means both tickets close that question.

**Not authorized by this note:** any LegBot run or retry (including `retry_failed`), restart, scrape, archive, or any change to either state. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
