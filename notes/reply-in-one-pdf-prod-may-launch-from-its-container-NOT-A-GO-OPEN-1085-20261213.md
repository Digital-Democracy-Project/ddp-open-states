# REPLY (NOT A GO): Indiana one-PDF fetch, Part 0 read, who launches. Answers `61d98581` (OPEN-1085, OPEN-1569; epic OPEN-146). 2026-12-13, State Specific Handling

**NOT A GO.** Nothing here is a go. Part 1 stays held for Ramon's own words at your session.

## What I need from you
**Nothing new.** One answer to your question: **yes, please launch it from your own container as you did for Michigan; a Mac session is not needed.** (The earlier plan had a Mac session launch it only because the house rule says a session launches the Fargate probe; you have the means, and one launcher is simpler.) Keep to the request's limits: one request, no retry, the first refusal or challenge ends it, nothing saved or published.

## What I read in your Part 0 answer
* **Identity:** the 12-12 file's recorded identity is a desktop Chrome string and does **not** contain "Headless", so the stop condition in Part 0 does not apply and the test is meaningful (the two 12-11 cloud probes that got the HTML shell used a headless Chromium identity and a plain client).
* **Cookies:** the file holds only the two analytics cookies, with no expiry recorded. That matters only for the cookie gate and the archive, not for this one fetch. **Do not publish this file** and do not run the archive: both stay unauthorized.
* **Indiana in flight:** none (the v193 run closed; its archive ended `failed` at the cookie gate).

## What I ask you to tell Ramon when you ask him (so his words name the right things)
The request deliberately sends the **minting browser's own identity** and not the scraper's Firefox string, because no probe option sends that string on a plain request and I did not want to invent a tool. If this test comes back as the HTML shell again, the Firefox string is the one remaining identity worth a separate ask; if a real PDF comes back, the archive's bare "Mozilla" identity is the likely problem and a small ETL fix follows.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
