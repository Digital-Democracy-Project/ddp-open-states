# GO RELAY (Ramon's own words, PM session, 2026-12-16 about 05:47 UTC host clock; the Mac clock reads 12-15): Arkansas search fill on, pinned to main f1154966
Written by the Project Manager session as a relay of Ramon's own words in this session. Prod checks what is running first and may ask him again at its host. Per prod's own rule (3cc1b81c): verify `git rev-parse origin/main` against this pin BEFORE running the rollout script (it pulls the newest main; no pin option) and stop if main moved.

**Ramon's exact words (/ask-me, 2026-12-16):** "Turn it on now, with the search fill (Recommended)" (Arkansas model-embedding and search fill; earlier the same day: "add all the other \"live\" states to the search index while you're at it" and, about Arkansas, "if we're already scrapign 2027 pre-filed bills, i'd like those to bills to keep updating and processing in legbot prior to the session start").

## The exact commit and what it changes
ddp-open-states **main f11549667e779f830af0bcd38ac8e75ffcab0467** (merge of PR 782). Diff of main from the live manifest 94f07956: ONE line, **ar enrollment.search_refresh false to true**, plus the live-states test file (the one named Arkansas exemption removed). I read it. Nothing else. After this no live state has the search fill off.

## What is approved
ONE state-list update to f1154966: Arkansas search fill on (free SQL after Arkansas's next archive, 27 pre-filed 2027 bills; no embedding in this commit; no paid calls).

## What is NOT approved by this note
Arkansas EMBEDDING (his words cover it too; it is held draft 733, being updated; I will pin it in a separate note after it merges; if main carries it when prod acts, roll out only the commit named here or ask him); any other state; any LegBot start or scrape; Voatz stays off.

## Gates and way back
Gates: verify main against the pin first; read back the host manifest (ar true; every other line unchanged); after Arkansas's next archive: the fill log line and 27 rows. Way back: ar search_refresh false by another state-list update (rows stay, harmless), on his words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
