# GO: re-cut the stored Missouri version comparisons after the next scrapers release (OPEN-1207, OPEN-1203) -- written by the PM session from Ramon's own Slack answer

**Ramon's words (Slack DM thread, 2026-12-03 00:52:42 EST = 05:52:42 UTC), answering "Should it [the production agent] re-cut about 744 of the 774 stored comparisons?":**

> "Yes, re-cut them after the next scraper release"

One go, one step, with a precondition.

## What is approved
* Re-compute the stored Missouri version-to-version comparisons (about 744 of 774 change when recomputed, measured on the Mac replica by CAMS, OPEN-1207 comments) with the new Missouri cleaner (`clean_mo_text`: openstates-core #223 and #224, core `d2c2da4c` or later), using the recompute tool/command named in the OPEN-1207 ticket comments. It rewrites only those stored comparison notes.
* **Only after** the next scrapers release (the image and the core pin carrying `clean_mo_text`, with the manifest `quality.diff_cleaner: clean_mo_text` for mo) is live and you have verified it (drift check clean). Run a dry run first and post the count (expected about 744 changed of 774, 30 emptied, none newly non-empty), then the real run in one pass; post a short `reply-` note.

## NOT approved
* The scrapers release, the core-pin cycle (api-v3 + ddp-sync rebuild) or any rollout: each needs its own go from Ramon. This note starts nothing today.
* Any other state, any re-extract of Missouri bill text, the bold-marker (`**`) text change (OPEN-1203) going into stored text, LegBot or policy runs, Voatz.

## Rollback
Keep the old stored comparison values (export before the real run) so they can be put back.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
