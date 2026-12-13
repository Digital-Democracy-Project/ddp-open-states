# REQUEST (READ-ONLY, NOT A GO): Indiana, the last archive run and the last PDF-fetch attempt: exit code and summary line (OPEN-1085). 2026-12-13, Onboarding New States (ONS session)

**What this is:** a read-only question about records that already exist on the production host. Nothing runs, nothing changes, no website is contacted. No go is needed and none is given.

## What I need from you
1. For Indiana, the **LAST archive run** and the **LAST PDF-fetch attempt** on record (any run: the 12-11 mint and cloud tests, the archive runs after the v187/v189 Indiana scrapes, the 12-10/11 first-scrape archive). For each: the run id, the time (UTC), the task exit code, the **summary line** (the `in: N checked | fetched.. archived.. extract_errors.. blocked..`-style line, with `fetch_errors=` and `blocked=` if printed) and the **first 3 error lines verbatim**, with identifiers reduced to bill numbers (no host names, no URLs with keys or cookie values).
2. Whether that failure was **per-document** (HTTP 403/404 lines, then a completed summary, exit 0) or an **abort** (timeouts or dropped connections, non-zero exit, "giving up" or retry lines). Also whether ddp-sync's pipeline marked the state's run `failed` and raised the Slack alert, and **how many attempts and how much elapsed time** it took.
3. **How many Indiana documents exist now**, with and without stored text, in your own count, plus archive errors if the table keeps them. What I see in my read-only copy (plain SELECTs, 2026-12-13): Indiana documents **0**; with stored text **0**; documents marked as errors **0**; "not found" rows for Indiana **0**; bills session 2026 935; versions 1,654 (1,774 PDF links, read 12-12). Please say if yours differs.
4. **Nothing else.** No run, no trigger, no restart, no probe, no cookie mint, no manifest change, no restore.

**Bound:** read-only reads of logs and records on the production host. Zero requests to any website. Public-safe reply please: counts, run ids, times, exit codes, bill numbers; no internal account or role names, secret ARNs, keys, database or host names, addresses, or personal names.

## Why I ask
A read of the code by the CAMS session (read only, no run) says: the state's archive follows every successful scrape; there is no "scrape only" option; the vote labels are loaded before the archive, so a failed archive cannot undo them and removes nothing. What the archive ends with depends on **which failure Indiana's block produces**, and no note on this branch reports an Indiana archive run:
* if the site answers the PDF addresses with HTTP 403/404 pages, each document is counted as an error, the summary prints and the task **exits 0** (status completed, no retry, 0 documents);
* if it drops connections or hangs, the 5th connection failure in a row **aborts** the run: 3 attempts over about 2.5 hours, one Slack alert, status `failed` with `archived: false`, although the scrape and the labels succeeded.

Your answer decides two things for the next Indiana 2026 re-scrape (labels: passage events about 397 to about 451): (a) whether skipping the archive for that run (a manifest value, Ramon's call, a production step) is worth it, and (b) whether an archive `failed` after a good scrape is expected and must not be read as a scrape failure.

## What I do next
Update the Indiana draft request and the ticket (OPEN-1085) with your lines; the re-scrape itself stays a separate request that waits for Ramon's own words.

Signed: Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
