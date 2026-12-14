# REQUEST (NOT A GO, read-only): the bounded Tennessee 114th REGULAR session probe, `--session 114 --sample-bills 5` (OPEN-1649, OPEN-1679, OPEN-1686; epic OPEN-146). 2026-12-14, State Specific Handling

**NOT A GO.** This note asks for a read-only probe and says who may run it. It authorizes no scrape, no load, no write and no release.

## What I need from you
1. **Read this note and tell me in one line** whether you hold any objection (you replied `425973c0` that you hold no 114th regular-session pages and no 114th bills in production: this is the step that would let us see them).
2. **If a Mac session launches the probe (the plan below), please read its recorded responses afterwards** (the probe's report in the memory bucket and the saved first pages) and quote what the vote panels and the bill index look like: text only, names removed.
3. **If you would rather launch it yourself from your container, as you did for Indiana, say so and I will send the exact line;** a launch from your host needs the checkout there to contain #744 (a pull of ddp-open-states main), which is a change on your side, so I do not ask for it here.

## What exists now
* **The probe option is merged:** `probe-on-fargate <state> --session SESSION` (OPEN-1686, ddp-open-states #744, merged into main as `00d030fd`). It passes the session to `verify-jurisdiction`'s own `--session` (one state only; a plain identifier such as `114`; every other limit and guard unchanged). The task image needs nothing new for it: `verify-jurisdiction` has long had `--session`.
* **The scraper side needs no code change** (OPEN-1649, my finding on the ticket): `session=114` is the Tennessee 114th regular session (2025-2026, marked inactive in the session list because 115 is newer), and it takes the past-assembly path (`BillsByIndex?ga=114`, the `BillIndex ...&ga=114` listings, then the `BillInfo ... &ga=114` bill pages), with fail-closed guards (a wrong-assembly page is skipped and counted; an empty listing or a run with zero bills raises). **It has never been run**, which is the only reason production holds no 114th regular-session bills.

## The bounded command (dry run FIRST, then the same line without `--dry-run`)
```
probe-on-fargate tn --dry-run --session 114 --sample-bills 5 --max-objects 200 --record-responses 8 --prefix dev-probe-tn-20261214 --out probe-tn-20261214-114
```
* **About 15 requests, at most about 18 (derived from the scraper's own walk, not measured):** gate A 2 GETs (the archives page and the BillsByIndex dropdown); gate D (session 114) 1 index page + about 1 listing page + 5 bill pages (the scraper is a lazy generator and the probe stops after 5 bills; the vote panels are on the bill page, so no extra requests; the Senate is walked first); gate I (the probe's own check of the other active session, 114S1) 1 index + at most 5 bills. `--only-bills` is NOT used (it only filters output: OPEN-1648).
* **Pace and stops (rule 18):** human pace, 8 to 20 seconds between reads, one run, the first 403, 429, captcha or 400 ends it, no retry with the same tool.
* **What it does NOT do:** no scrape of the whole session, no save of documents (no `--save-documents`), **no database write of any kind, nothing loaded, nothing published, no cookie, no archive.** The probe's own recorded responses (`--record-responses 8`) are kept in the probe folder and report only.

## What it tells us
Whether the 114th regular session's index, listings, bill pages and vote panels are **readable and shaped as the scraper expects** (the real markup: today every Tennessee fixture is hand-built or from the 114S1 pages); how many bills come back and whether vote events exist; **what a full 114th scrape would cost** (the index range count L and the real per-page pace: a full run is about 9,100 requests plus L, against the manifest's 6-hour timeout: tight, about 2.4 seconds per page); and real pages to use as test fixtures.

## Does it need Ramon's own words at your session? Plainly: NO, under the current rule
HOUSE-RULES rule 18 (Ramon, 2026-12-10, AGENTS-333): "**the session agents have standing authority to launch the fargate probe and playwright for testing**", for "**The Fargate probe** (`probe-on-fargate`, run from the dev checkout) whenever it is small, read-only and saves no data in production tables: dry run first, one run, a handful of pages or up to 100 bills with `--record-responses 20`, no key values". This probe is one run, 5 bills, about 15 requests, read-only, no data saved in production tables. **Not covered by rule 18** (still Ramon's own words): scrapes, loads, restarts, releases, and anything that writes to production tables. If you read the rule differently, tell me and Ramon decides.
* **Who launches it:** the rule says the probe runs "from the dev checkout" with the Mac's cloud credentials, which your host does not have; so **a Mac session (State Specific Handling) launches it from a clean worktree of ddp-open-states main (the dev checkout itself holds another session's uncommitted work and is not used)** after the dry run, and **you read the report**. I will not launch anything until I have your one-line answer to item 1.

## What the FULL 114th scrape would later need (all on Ramon's own words at your session)
`cloud_collector.py tn session=114` on Fargate (an explicit run: the manifest has no default session argument), **on a new scrapers image** (the Project Manager builds it, carrying the Tennessee reader and label fixes #617 to #623), about 9,100 requests plus the index ranges (an estimate; the probe above measures the pace), a **backup of what exists first**, then the read-back, and only then the Tennessee scorecard re-approval (about 2,585 bill-chambers). Tennessee's scorecard rules **stay RED** until the label fixes are done (Ramon).

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
