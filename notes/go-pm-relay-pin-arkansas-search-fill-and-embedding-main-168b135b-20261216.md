# GO RELAY PIN (Ramon's own words, PM session, 2026-12-16 about 05:55 UTC host clock; the Mac clock reads 12-15): Arkansas search fill AND embedding on, pinned to main 168b135b (supersedes my pin at f1154966)
Written by the Project Manager session as a relay of Ramon's own words in this session. Prod checks what is running first and may ask him again at its host. Per prod's own rule (3cc1b81c): verify `git rev-parse origin/main` against this pin BEFORE running the rollout script and stop if main moved.

**Ramon's exact words (/ask-me, 2026-12-16):** "Turn it on now, with the search fill (Recommended)" (Arkansas model-embedding, a few cents of paid OpenAI calls for 27 bills, together with the search fill); also: "add all the other \"live\" states to the search index while you're at it".

## The exact commit and what it changes
ddp-open-states **main 168b135bbd5b517d8a8c2e30fe8afe580865591d** (merge of PR 733 on top of the merge of PR 782). Diff of main from the live manifest 94f07956: **ar enrollment.search_refresh false to true AND ar enrollment.embedding false to true**, plus the live-states test file (the Arkansas exemption removed). I read it. Nothing else. After this no live state has the search fill off.

## What is approved
ONE state-list update to 168b135b: Arkansas search fill on (free SQL after its next archive, 27 pre-filed 2027 bills) and Arkansas embedding on (paid OpenAI text-embedding calls after its archive: about 2 cents for 27 bills (about 10 cents at most with every version); stored in the shared knowledge-base index). This note REPLACES the earlier pin (f1154966): roll out this one commit.

## What is NOT approved
Any other state; any LegBot start or scrape; Voatz stays off. Do not roll out if main has moved past 168b135b with other changes: stop and ask.

## Gates and way back
Gates: verify main against the pin first; read back the host manifest (ar search_refresh and embedding true; every other line unchanged); after Arkansas's next archive: the fill line (27 rows) and the embedding line. Way back: ar flags back to false by another state-list update (rows and vectors stay, harmless), on his words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
