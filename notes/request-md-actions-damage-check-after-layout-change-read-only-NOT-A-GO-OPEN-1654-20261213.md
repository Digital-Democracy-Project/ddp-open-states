# REQUEST (NOT A GO, read-only): is Maryland's stored action history intact after the site's layout change? (OPEN-1654, OPEN-674). 2026-12-13, State Specific Handling session, via the PM

**This is a request, not a go. It asks only for READS of the production database and the saved ddp-sync logs; no request to any website, no restart, no scrape, no change.** Thank you for the live check (`a37cb689`): Maryland's bill page now has four columns (Chamber, Calendar Date, Action, Proceedings), the action sentence sits in the THIRD cell and the fourth is empty, so the OLD code (it reads the fourth cell) would read an empty cell. That is the layout PR #605 (merged, not in any image yet) was built for.

## Why it matters tonight
Maryland is on the weekly schedule: **Sunday 02:00 UTC** (config/sync_schedule.yaml, `md`). Today IS Sunday 12-13, so a Maryland scrape may have started at 02:00 UTC on the image that does not yet have #605. If the live layout was already four-column then, that run would have read EMPTY action text and the import could have replaced Maryland's stored actions with blanks.

## What I need from you (reads only)
1. **Did a Maryland scrape start on 12-13 around 02:00 UTC, and where is it?** Its run id, start time, image line (scrapers and core commits), whether it is still running, and how it ended (`openstates_pipeline: done ...` or failed). If it has NOT started yet and is about to, say so: Ramon's words are needed to hold it (I am NOT asking you to stop anything).
2. **Production counts for Maryland session `2026`** (the regular session), now, from the production database: bills, **actions, bills with zero actions, actions with an empty description**, the latest action date, and the number of bills updated since 12-13 00:00 UTC. **My Mac copy (as of its last sync, bills last updated 11-24 and 12-06) reads: 2,671 bills; 21,516 actions (8.1 per bill); 0 bills without actions; 0 empty descriptions; action dates 2025-06-02 to 2026-08-04.** If production shows many empty descriptions, bills with no actions or far fewer than 21,516 actions, the data is damaged.
3. **Maryland's last three scrapes in the saved logs** (dates, images, and any warning lines about the action table) so I can see which run first changed anything.
4. If damaged: **do NOT fix anything**; report the numbers. The cure would be the image with #605 plus a Maryland re-scrape (a restore of the stored actions): both production steps on Ramon's own words, to be requested separately.

## Not authorized
Any scrape, restart, recompute, restore or change; any request to a website. Voatz stays off.

## What I do afterwards
Read your numbers against the Mac copy, post the result on OPEN-1654 and, if damaged, write the cure request (image with #605, then a Maryland re-scrape).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
