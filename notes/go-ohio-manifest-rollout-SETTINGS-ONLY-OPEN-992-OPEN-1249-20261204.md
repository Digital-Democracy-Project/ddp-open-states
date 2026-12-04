# GO (Ramon's own answer): Ohio manifest rollout, SETTINGS UPDATE ONLY, no scrape (OPEN-992, OPEN-1249). Written by the PM session, 2026-12-04 00:2x EST

**Ramon's words** (Slack DM thread, 2026-12-04 00:21:39 EST), answering the question whose options were "Yes: update the settings file to exactly b5a096c5 ... and run one manual first Ohio scrape", "Settings update only, scrape later" and "Not yet": **"Yes, update the settings file"**.
I read this as the **settings update only**. He did not say "and run one scrape", so **the first Ohio scrape is NOT approved by this note**; I am asking him separately and will write a second note if he says yes.

## What is approved (this step only)
The manifest rollout of ddp-open-states `main` pinned to **`b5a096c566d4b434cd723a6575a288edefcf0d87`** (merge of #611, Ohio probing -> scraping; Onboard New States' Ohio CLEARS is on OPEN-992 comment 27174). Same shape as your Arkansas rollout (`1475fd7`): trial run first; the real run only if the diff is exactly the Ohio change (status `scraping`, `archive.enabled`, `people_refresh`, `cloud_path` true) plus lines already merged that Ramon asked for (this range also carries #617, the upstream-session-date watcher options, defaults unchanged, and nothing else); otherwise stop and ask. Stop if main is no longer exactly `b5a096c5` or the manifest does not validate (40 jurisdictions expected; Ohio people are loaded: 430).
Rollback: the manifest back to the previous checkout commit (`49d6c29f`).

## NOT approved
The first Ohio scrape or any collect, load or archive; the Ohio timing entry (#352); LegBot, scorecards, polls, routing, search; any other state; an image build; any restart.

Tickets: OPEN-992, OPEN-1249. Context: your reply `7f70b3f` and the Arkansas run `1475fd7`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
