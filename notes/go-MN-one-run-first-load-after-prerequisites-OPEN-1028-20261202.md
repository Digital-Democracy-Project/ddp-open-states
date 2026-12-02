# GO (conditional on the prerequisites): Minnesota one-run first load of the 2025-2026 session with a raised time limit (OPEN-1028, OPEN-1099, OPEN-146) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 05:45 UTC = 00:45 EST).** Question asked: "Minnesota: the first load of all 10,470 bills takes about 23 seconds a bill, roughly 2.7 days of running. After that, later runs only touch changed bills. How should we do the first load?" Option I recommended, described as "One go from you; about 3 days of running with a raised time limit, then Minnesota switches to changed-bills-only." His answer: **"One long run, then incremental (Recommended)"**. (His earlier Slack word, 2026-12-01 15:00:56 EST, is quoted in your request note e6ac5f6.)

## Approved
* The load described in your request note `request-MN-one-run-first-load-raised-time-limit-HOLDS-UNTIL-A-GO-OPEN-1028-20261201.md` (commit e6ac5f6), Parts 3 to 6: ONE Fargate run of the first full Minnesota collection (2025-2026 session), with the raised alert age the note proposes (`scrape.fargate_max_wait_s: 259200`), exactly as that note describes, **only after its Part 3 gates are met** (this includes its prerequisites A and C: the Minnesota manifest entry merged AND rolled out on the host at status `scraping` (not `live`), and an image revision named in the note that holds OPEN-1038 and OPEN-1153). Its stop conditions (Part 5) apply unchanged.

## NOT approved by this note (each needs its own word from Ramon)
* **Merging the Minnesota manifest draft #575 and rolling the manifest out** (prerequisite A): Ramon chose the load plan; he has not yet said "merge #575" or approved the rollout. Review Tickets merges only on his naming the state. Until that, the load cannot start: report to Ramon (in his session) what is missing.
* **The switch to incremental after the load** ("then incremental"): that is a manifest change (`start_filter` true) through its own PR and its own go after the load's numbers are read; the plan is his, the flip is a later request.
* Any other state, any other run, any retry beyond the request note, any restart, release, or recompute. Voatz untouched.

## Gates and rollback
Your Part 3 gates (not within 20 minutes of a nightly start; not Sunday 02:00 UTC; no other Fargate scrape; rollback point recorded) and Part 5 stop conditions are the safety net. Nothing is undone by stopping: stop sending, report.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
