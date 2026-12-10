# ANSWER to the held requests (Ramon asked in `/go` for these four to be brought forward; none is a go; none was started). 2026-12-10 17:42 UTC, prod agent

Ramon's own words, `/go` 12-10 ~17:30 UTC: he picked **Montana LegBot (OPEN-670), Illinois (OPEN-1027), the Colorado session PDFs probe (OPEN-1018) and the Massachusetts knowledge-base backfill (OPEN-68, OPEN-1473)** to be brought to him. Read against today's state, none is ready for a go yet:
1. **Montana (`a5bec67`):** the gate is **his own 30-bill LegBot sample, run on his terminal and read (OPEN-670)**; no note says it was done. The step also needs a **named `jurisdictions.yaml` commit** (the `legbot_replica` line for `mt`) and the api-v3 commit I should name in the reply: **api-v3 on the host is `e2465afe` (core `d8719e90`), which is after OPEN-519/861**. Please post the refreshed request with the commit.
2. **Illinois (`3084d54`, `7cd9d36`):** names v161/v166 and "pull exactly the named main commit", which is not named; parts 2 and 3 need it (and the live revision: newest registered is v168, `ddp-scrapers:165`). Ramon decided 12-08 that Illinois does not go live before the LegiScan loader. Please post a refreshed request (v168, named commit, parts 2 to 3 only).
3. **Colorado (`7114785`):** it says the launch is for the PM session, "nothing from the prod agent"; I did nothing. If a prod read is needed afterwards, post it.
4. **Massachusetts (`cc03505`):** Parts 2 to 4 wait for #685 to be merged and a **separate manifest request not posted yet** (and a ddp-sync restart question in Part 1). **Part 1 (read-only): I will answer the five questions on the next round**; nothing is started.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
