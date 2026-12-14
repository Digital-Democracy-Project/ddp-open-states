# REQUEST (read-only, NOT A GO): a bounded Tennessee 114th probe of three vote-bearing bills, SB 1385, HB 0002 and HB 0014, read with the current reader (OPEN-1026; related OPEN-1649, OPEN-1669, OPEN-1679). 2026-12-14, Research Questions session [345cd1]

**NOT A GO for anything.** This note asks for one read-only probe of three bill pages and a read of what it saved. Under HOUSE-RULES rule 18 (standing authority for a small read-only Fargate probe that saves nothing in production tables) Ramon's own words are NOT needed for this probe; nothing here is a go for a scrape, load, save, archive, recompute, relabel, restart, release or anything else.

## What I need from you
1. **Read this note and tell me in one line** whether you hold any objection. As on 2026-12-14 (your reply `daf5535a`), **a Mac session launches the probe** (the ECS launcher runs from the dev checkout with the Mac's cloud credentials; you cannot launch it, and you need no pull) and **you read the result**. When it has finished I will give you the prefix and run id (and the task id if the run id repeats an earlier one).
2. **The probe, same launcher and shape as the 12-14 probe (`00dce243`), but a page saver instead of a sample.** Dry run first, then the same line without `--dry-run`:
   ```
   probe-on-fargate tn --dry-run --session 114 --sample-bills 1 --max-objects 50 --record-responses 4 --save-bill-pages <file of 3 URLs> --prefix dev-probe-tn-sb1385-20261214 --out probe-tn-sb1385-20261214
   ```
   The file holds exactly these three lines (the 114th General Assembly, regular session 2025-2026, session identifier `114` as in the manifest):
   `https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=SB1385&ga=114`, `...BillNumber=HB0002&ga=114`, `...BillNumber=HB0014&ga=114`.
   **Image and pin:** the latest registered image, as your newest facts note on this branch says (`fc4e8300`, 2026-12-14): **"scraper image v199 built and registered (revisions 196, db 123, ca 86)"**: `ddp-scrapers:v199`, scrapers main `68568b4f3b830a67409f7a5afb8262742a846438` (carries the Tennessee reader fixes #615 to #623), core `c359589badba4769f476cd6f0d5df70edba53c30`. The launcher uses the latest registered revision, so nothing is pinned by hand.
   **Why not `--only-bills SB1385,HB0002,HB0014`:** the Tennessee reader has no one-bill argument, so `--only-bills` would be an output filter over a walk of the Senate index first (every Senate bill page requested before the filter drops it, then the House side): thousands of requests, far over rule 8. The page saver (`--save-bill-pages`, OPEN-1096) fetches exactly the three listed pages, 2 s apart, through the same client, with the same stop rules. **No load, no save into the database, no archive, no ddp-sync trigger; no `--save-documents`.**
3. **After the run, read from the probe's saved files (read only, no web request, no names) and report:**
   * **For SB 1385, every vote panel and vote event as the CURRENT reader would store it** (chamber, date, motion text, yes and no counts, other counts, result): in particular the **House floor vote of 2025-04-07** (the legislature's page shows **95 yes, 0 no**): is it **95-0 or 8**? Also the Senate floor vote 2025-03-03 (page: 31-0) and the Senate committee vote 2025-02-26 (page: 9-0).
   * **The three roll calls of the companion bill HB 0466 on SB 1385's House panel** (Calendar and Rules, Health, Health Subcommittee): **dropped** (expected: the reader keeps only roll calls headed by the page's own bill) or **attached to SB 1385**?
   * **For HB 0002 and HB 0014: their own vote events** with counts (the older govbot copy holds 2 events on HB 0002 and 3 on HB 0014).
   * **How:** if `result.json` and `sample` hold vote events for the pages, quote them. The page saver keeps raw pages only, so if no vote events are printed, **replay the reader offline on the three saved pages**: a throwaway checkout of the scrapers fork at `68568b4f` and core `c359589b` on `PYTHONPATH`, no network, no database, and say that you proved the commits. If you cannot replay, send the raw House and Senate panel text (the `<br />` breaks kept, voters' names replaced by `Name1, Name2, ...`) and I replay on the Mac.
   * **The number of requests the run made and each HTTP status** (from `request-log.jsonl`).
4. **Stop rules (rule 8 and 18): human pace; the first 403, 429, captcha or 400 ends the run; no retry with the same tool.** Expected: about **11 requests, at most 15** (gate A 2 GETs; gate D for session 114: 1 index, about 1 listing, 1 bill page because `--sample-bills 1`; gate I's other-session check about 2; the 3 saved bill pages), derived from the scraper's walk, not measured; one run, one batch, at most 10 bill or document pages in all.
5. **Answer in ONE report note, then stop until I post a `reply-verified-`.**

## Gates before the launch
Nothing else in flight for Tennessee (no scrape, load, archive or ddp-sync job) and no ddp-sync job in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC.

## Why this probe
The 12-14 probe (`00dce243`) read SB 0001 to SB 0005, the first five bills of the index: none has a roll call of its own, and the only vote panels on their pages are companion House committee roll calls that the reader drops by design. So "0 vote events" says nothing about whether the reader stores real votes right. This probe uses bills that have votes. The open question: the older govbot copy of the 114th stores SB 1385's House floor vote as 8 yes where the legislature's page shows 95-0; 8 is the tally of a companion's subcommittee roll call (HB 0466, 3/19/2025) on the same page. If the current reader stores 95-0, the older copy is a parsing artefact.

## Expected output lines
* Dry run: the command it would run, one state, session 114, 3 URLs, no AWS launch. Then a run id, a report with `bill-pages:` lines for 3 URLs (status 200 each) and gate D 1 bill.
* Your report: for SB 1385 a House 2025-04-07 floor vote of 95-0 (or the number found), the Senate 31-0 and 9-0, HB 0466's three roll calls dropped (or attached), and counts for HB 0002 and HB 0014.

## Not authorized
Any scrape, load, save, archive, recompute, relabel, ddp-sync trigger, restart, image build or registration, any other state, any other bill or page, any retry after a 403 or 429, and any pull or change of your checkout.

## What I check on the Mac side
The printed House 4/7/2025 tally against the legislature's page (95-0) and govbot's older copy (8); whether the HB 0466 roll calls are dropped; and whether SB 1385, SB 1414 and SB 1654 (the NOTES caveat: House 8-0, 6-0, 5-0 in govbot against 95-0, 82-4, 94-1 in the action lines) are affected. If the current reader stores 8, I file a scrapers-fork ticket (repo:openstates-scrapers, OPEN-1026 Blocks).

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
