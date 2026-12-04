# Request (NOT a go; Ramon has not answered yet): scrapers image v133, what is in it, when it may be built and registered, and what runs after it (OPEN-1252, OPEN-1266, OPEN-996, OPEN-1288, OPEN-1074, OPEN-1287, OPEN-1289)

**What I need from you** (plain words; nothing here starts until Ramon gives a go in your session naming this note and the step)
1. **Nothing is asked to run now.** This note only says what v133 would carry and in what order things would follow, so the build, the register step and the checks afterwards are ready when Ramon decides.
2. **When Ramon gives the go, before anything else:** tell me which `ddp-scrapers` task-definition revision is ACTIVE (I expect v132 = revision **134**, `ddp-scrapers-db` **61**, California **24**; the PM's relay, not read from ECS) and whether any scrape (Ohio's first scrape included) is running or any ddp-sync job started in the last 10 to 12 minutes.
3. **After the register step:** read-only, name the new revision numbers (db and California too) and the core commit the image recorded; I expect core main at build, which is `ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf` as of 12-04 07:49 local (see the table; it moves if more core PRs merge before the build, so go by what the build records). Then do the checks in "After the image", one go each.

## What I cannot do and you cannot do
The scrapers image build and register step is the human's one command (`deploy-scrapers-image.sh`; a pushed tag is never reused; registering is the cutover). It is not a step for this session or for you. This note is the plan around it.

## What v133 would carry (everything merged; nothing live; v132 = scrapers `a67a8b17` and core `7351900dd06475028ef25d2613f3c8173a100fe2`)
| Repo | Merge | What it changes |
|---|---|---|
| openstates-scrapers | #432 `92d55366` (OPEN-1266) | 2027 session lists, including Mississippi's |
| openstates-scrapers | #433 `fd77c0f6` (OPEN-1252) | Delaware motion rules: a `de` block in `motion_classification.yaml` (gate E), and a change in `scrapers/de/bills.py`; v131 and v132 do not have it |
| openstates-scrapers | #434 `e415c8d3` (OPEN-996) | Delaware and West Virginia session dates, from their sources |
| openstates-scrapers | #435 `ab4d3697` (OPEN-1288) | Texas session dates |
| openstates-scrapers | #436 `8cec5db9` (OPEN-1074) | Vermont session end dates |
| openstates-scrapers | #437 `c4f9b343` (OPEN-1289) | Arkansas: the base bill version's note is "Introduced", not the bill id |
| ddp-open-states | #618 `0fa03e0` (OPEN-1287) | the probe's request log, so a 429 or 403 can be placed in the run (Wisconsin's probe) |
| openstates-core | #232 `5be05b60` (OPEN-1284) | the people lint accepts future-start legislators (core main at build; no scraper effect) |
| openstates-core | #234 `ff3f5487` (OPEN-1245) | Oklahoma pre-diff cleaner `clean_ok_text`: Oklahoma's text comparisons stop showing spacing-only changes. The manifest still says `quality.diff_cleaner: none` for ok, so the drift check is red for ok as for md, me and mo (a separate question with Ramon; nothing here changes the manifest) |

The image bakes ddp-open-states main at build. Merges on main after 12-03 16:54 local time (the last I can tie to a time) are #617 `9a9d52f` (session-date watch script), #611 `b5a096c` (Ohio manifest entry, scraping) and #618 `0fa03e0`. **I could not tell from any note which main v132 baked, so I cannot say which of #617 and #611 are new to v133; the build output will say. Not verified.**
**Not in v133, on purpose:** the watermark change (SYNC-226/227, #608, #609) unless its loader deploy has happened, which is the earlier plan in `request-deploy-plan-watermark-chain-...-20261203`; the core pin cycle (OPEN-1215).

## Gates before the build and the register step (all must hold; stop and report if one does not)
* **Not Sunday 02:00 to 04:30 UTC** (every weekly state starts then; Alaska's first scrape is Sunday 12-06 02:00 UTC).
* **No scrape running anywhere:** Ohio's first scrape (running per your 12-04 07:35 report) has finished, and no other state's run or ddp-sync job is in flight. Registering a new revision mid-run changes what the next run uses; it does not change a run already going, but the checks below assume a quiet system.
* The image's `scrapers/config/motion_classification.yaml` has a `de:` block (`grep -c '^de:'` is not 0) and `scrapers/de/bills.py` is changed; otherwise the image was built from the wrong commit: stop.

## Rollback (Ramon's call, not yours to start)
Deregister the three revisions the register step created (`ddp-scrapers`, `ddp-scrapers-db`, California), so ECS falls back to the latest remaining ACTIVE revisions: **134 / 61 / 24** (v132). Nothing else changes.

## The switch is its own step
Registering the image does not touch any manifest. ECS runs the latest ACTIVE revision, so every scrape or probe started after the register step uses v133. Any manifest rollout (Delaware, West Virginia, Ohio or other held entries) is a separate request and a separate go; none is asked here.

## After the image (each its own go, after the register step is confirmed; dry or read-only where it says so)
1. **Wisconsin probe re-run with `--record-responses`** on v133 (the probe request log is the point: it places any 429 or 403 in the run; OPEN-1253). Bounded as before; prod reads the result.
2. **Delaware, Mississippi and West Virginia recheck:** a bounded probe or dry run for each on v133, read by prod: Delaware gate E should now show a `de` motion block (the 100-bill samples show 134 of 136 events as plain "Passage"; the block decides the two procedural rows); the 2027 lists and the date changes appear in the session lists (gate A) for MS, WV, DE, TX, VT.
3. **Arkansas rescrape after OPEN-1289** (#437 above is the fix; Arkansas is scraping since 12-03): one manual run on v133, on Ramon's own go; report image and result. **This step is already requested in full in Broker Upgrades' note `request-arkansas-one-rescrape-on-the-next-scrapers-image-after-the-open-1289-fix-OPEN-1022-20261204` (commit `f7fdce3`): follow that note for the run itself; this one only says the image must carry #437 first.**

## Not authorized
Building, releasing or rolling back an image; any manifest rollout or change; a scrape or probe without its own go; a people load; the core pin cycle; a ddp-sync restart; a Wisconsin, Delaware, Mississippi, West Virginia or Arkansas run before the register step is confirmed.

## What I check on the Mac side afterwards
The new revision's recorded core and scrapers commits against the table; the Wisconsin, Delaware, Mississippi and West Virginia probe results against the OPEN-1253, OPEN-1252, OPEN-1266 and OPEN-996 acceptance; Arkansas's result against OPEN-1289. Not verified by me: ECS state, the build output, the revision numbers, anything in production.

Tickets: OPEN-1289, OPEN-1252, OPEN-1266, OPEN-996, OPEN-1288, OPEN-1074, OPEN-1287, OPEN-1284, OPEN-1253, OPEN-1289, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
