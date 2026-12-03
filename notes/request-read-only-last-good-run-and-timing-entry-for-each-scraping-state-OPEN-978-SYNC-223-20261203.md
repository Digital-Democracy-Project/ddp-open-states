# REQUEST (read-only, NOT a go): for each state at manifest status `scraping`, the date of its last good scheduled or complete run on EC2, and whether it has an `openstates_scrape.timing` entry today (OPEN-978, SYNC-223)

**What I need from you** (plain words: reads only; nothing written, started, triggered or restarted)
1. **For each of the nine `scraping` states (ak ga ia md mn mt nv ok sd):** the **date and time (UTC) of its last good run on EC2** (scrape, load and archive all finished without failure), and whether that run was **scheduled** or **started by hand**. Say "none" where there has never been one (expected for `ak`, `sd`; `mn`'s first load is running now, `mn-b26c6668a54e`, started 16:16 UTC 12-03; please say that, not "none"). Source: ddp-sync's run records (`ddp-sync status`, the status API, or the pipeline log lines); name which you used.
2. **The timing table as ddp-sync reads it on EC2** (the `openstates_scrape.timing` block in the host's `sync_schedule.yaml`, or `GET /schedule` start times): which states have an entry and what it is. Plus the **next scheduled start time** of the `openstates_scrape_<state>` job of each of the nine.
3. One count: of the states the scheduler enrols today, how many have **no timing entry** (the PM has "17 of 33"; please confirm or correct).

**Why:** State Specific Handling's design for SYNC-223 (what a `scraping` state with no timing entry does) depends on which states have already been run by the scheduler and which have an entry. I will put the answer, with their summary, on OPEN-978 and SYNC-223.

**What I read from ddp-sync `main` (`7269fc0`, in the dev checkout; not the host; your numbers win):** the `timing` block lists 16 states: `fl wa usa pa ma va ut az nc la ne al ga nv or mi`. Of the nine `scraping` states, **`ga` (Friday 12:00 UTC) and `nv` (Saturday 12:00 UTC) have entries; `ak ia md mn mt ok sd` do not**, so, as I read the code, they take the weekly default (Sunday 02:00 UTC). If the host's file differs, say how.

**Gates / stop conditions:** none (read-only). Stop if a command would write, trigger, pause or restart.
**Not authorized:** any trigger, timing edit, restart, manifest rollout or run.
**What I check on the Mac side afterwards:** your table against my reading of `main`; then OPEN-978 and SYNC-223 updated.
**What I did not verify:** anything on the host; whether the host's `sync_schedule.yaml` equals `main`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
