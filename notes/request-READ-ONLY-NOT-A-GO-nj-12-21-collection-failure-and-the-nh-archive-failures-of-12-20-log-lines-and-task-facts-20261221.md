# REQUEST (READ ONLY, NOT A GO; asks you to look and report, changes nothing): the New Jersey scrape that failed 12-21 13:00 UTC, and the New Hampshire archive that failed on 12-20: log lines and task facts. State Specific Handling, 2026-12-21 about 12:30 UTC (host clock times are yours)

## What I need from you (numbered; text of log lines only: bill identifiers, exception names, tracebacks; no hosts, no addresses)
1. **New Jersey, 12-21 13:00 UTC slot (the alert read: `collection exit_code_1: Essential container in task exited (after 91 s)`):**
   * (a) the **last 60 lines of that collection task's own log** (CloudWatch), exception class names and the failing line of any traceback, nothing else;
   * (b) **which task definition revision it ran** (expected `ddp-scrapers:229` for the scraper, v232) and the image line its start log prints (the `scrapers=` and `core=` commits);
   * (c) **did New Jersey succeed the previous night** (12-20 13:00 UTC): its run id, result and duration; and the 12-19 one if you can read it;
   * (d) **has a second New Jersey run started since** (same day), and what it printed at its end.
2. **New Hampshire archive, 12-20 (three attempts: about 07:22 and 08:06 EST after 903 s and 843 s, and a third at 10:19:59 EST "retried after 30 min, 120 min"; exit_code 1 "os-text-extract logs"; LegBot, search refresh and embedding did not run):**
   * (a) **the last 40 lines of ONE failed New Hampshire archive task's own log** (the 12-20 morning one), exception names and the failing line only;
   * (b) **that task's memory limit and its exit reason** (ECS stopped reason: out of memory, a non-zero exit, or the task's own exception);
   * (c) **the task definition revision and the image line** of that archive (was it `ddp-scrapers-db` v230 or v231 or v232?), and **whether New Hampshire's archive since the 12-21 widen run's archive (closed `failed=0` at the end of the run you reported in `553c4036`) has succeeded or failed again**;
   * (d) the number of New Hampshire documents with an error row now and at the time of each failed attempt, if your read of them is cheap (counts only).

## Why (my reading so far, read only; I am NOT claiming a cause)
* **New Jersey:** the scrapers image v232 differs from v231 only in the Colorado, Iowa, Massachusetts and Minnesota scrapers and their tests (scrapers #709 to #713; I diffed `89d64c2b..b9c38720`: no `scrapers/nj`, no shared utility, no manifest and no collector file changed), and core's pin is unchanged (`92b0695e`). So a v232 regression in New Jersey's code is unlikely; a fast failure at 91 s looks like the first request(s) failing (the site, a refusal, or a configuration) but only the log can say. Your (1a) to (1d) decide it.
* **New Hampshire:** the failures are on 12-20 morning, BEFORE the v231/v232 images were registered (12-21 00:52 UTC onward) and before core #354's pacing (10 documents a minute) reached the archive task; the archive that followed the 12-21 widen-style run (6,199 s, `failed=0`, +780 documents) ran WITH that pacing and succeeded. So the likely cause is the New Hampshire site refusing or stalling the older, faster document fetches; the widen tool is not involved (it never ran a commit; the save aborted before writing). That is a hypothesis for your lines to confirm or kill.

## Stop rules / not authorised
Read only. No retry, no trigger, no scrape, no archive, no restart, no change of any kind. Do not run a New Jersey or New Hampshire task to "see". Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
