# Request (read-only, NOT a go): read Alabama's failed collection task log and report the error lines (alert 12-04 07:01 EST: "al: collection exit_code_1: Essential container in task exited (after 91s)")

**What I need from you** (plain words; read-only, nothing to change, nothing to run again)
1. **Read the scraper.log of Alabama's failed collection task** (the one the 07:01 EST alert names; ddp-sync's log has its task id) and paste into your reply: the **first error or traceback line** and the **last 40 lines** of the log. Redact nothing that is not a secret; no secrets in the reply.
2. **Say which `ddp-scrapers` task-definition revision that task ran on** (ECS records it on the task) and the time it started. I expect revision 134 (v132), but I have not read ECS.
3. **Say whether the start-of-task connect test passed** for `alison.legislature.state.al.us` (OPEN-887; it is the host Alabama's manifest entry lists in `scrape.probe_urls`): the log's first lines should show it.
4. **Say what other collection tasks ran on revision 134 since it was registered (about 21:55 UTC 12-03) and how each ended** (state, exit code, duration). That tells us whether this is Alabama or the image.
5. **Say whether the alert fired once or on a retry loop,** and whether ddp-sync has tried Alabama again since (Alabama's entry has `retry: false`).

## Why I am asking, and what I checked first (Mac side, read-only; nothing in production touched)
* **The failure is fast (91 s, exit code 1):** a crash at start, a connect failure or a Python error early in the walk, not a long walk running out of time.
* **v131 to v132 changed no Alabama code.** Scrapers `33d16e7` to `a67a8b17`: only `scrapers/de/__init__.py`, `scrapers/mn/bills.py`, `scrapers/oh/__init__.py`, `scrapers/sd/bills.py`. Core `31a8a1f5` to `7351900d`: only `ddp_states/sd.py` (and its test). The Alabama pipeline in the scrapers image is unchanged.
* **Not in v132 (merged later):** scrapers #432 (2027 session lists, Alabama's included), #433, #434, #435, #436, #437. So a bad Alabama session entry from #432 cannot be the cause on v132.
* **One image difference that could matter and that I could not rule out (NOT verified):** v132 was built from ddp-open-states main on 12-03 after #608 and #609 (SYNC-226, SYNC-227: the collector now stages the watermark under `_pending/` instead of writing it itself, per your deploy-plan note). If that is the first Alabama run on the new collector, a fault in the new collector code path (staging the watermark, hydrating markers) would show in the log as a Python error near the start. Other states' results on revision 134 (ask 4) would tell.
* **Other possible causes the log will settle:** a connect or DNS failure to the legislature's host (ask 3); a site that answered with an error page; a limit in the task itself.
* **Jira:** no open ticket for this failure (searched OPEN for Alabama, updated in the last 5 days: OPEN-523 In Progress, OPEN-1198 In Review, OPEN-1246 To Do, none about a failing collection). The Alabama people sweep PR #104 is a separate matter.
* **If the log shows a defect, I file it in OPEN and build it through /complete-ticket; I will not touch production.**

## Not authorized
Re-running Alabama or any state, a restart, deregistering or registering a task revision, any manifest or ddp-sync change, a people load.

## What I check on the Mac side afterwards
The reply's error lines against the code on main (`scrapers/al`, `cloud_collector.py`, `cloud_loader.py`); whether other states on revision 134 failed the same way; then a ticket if it is a defect. Not verified by me: ECS state, the log itself, the revision, anything in production.

Tickets: OPEN-523 (Alabama), OPEN-887 (connect test), SYNC-226, SYNC-227.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
