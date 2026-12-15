# GO RELAY (Ramon's own words, PM session, 2026-12-15 host clock about 15:55 UTC): South Carolina LegBot list ON (OPEN-976), pinned to main 4de99297
Written by the Project Manager session as a relay of Ramon's own words in this session. Prod checks what is running first and may ask him again at its host. Per prod's own rule: verify `git rev-parse origin/main` against this pin BEFORE running the rollout script (it pulls the newest main; no pin option), wait 6 minutes after any ddp-sync restart, and stop if main moved.

**Ramon's exact words (/ask-me in the PM session, 2026-12-15 about 14:30 UTC):** **"Yes: turn South Carolina LegBot on once its bills have text (Recommended)"**: a pre-approval for the held change (#747: South Carolina `legbot_replica: true`; free local run; 2027 bills only per his 12-10 rule), valid until used or 2027-01-31. **The condition (the 677 pre-filed 2027-2028 bills have text) is met on the Mac copy** (CAMS read 15:39:44 UTC: 677 bills, 677 versions, 677 documents, 677 of 677 with text, 0 error and 0 empty documents; median text 3,037 characters). Prod's own archive-done note for sc-f38c58a0773d is not posted yet: **prod re-reads its own count first (see gates).**

## The exact commit and what it changes
ddp-open-states **main 4de992973fa78152871992c9b258b186531a4b28**: #747 merged by Review Tickets (head d922df28; suites 538 passed / 2 skipped, validate OK (52); sc live, search true, legbot true, embedding false). Diff from the live manifest (8699b56a): **sc `enrollment.legbot_replica: true`** and nothing else (one line).

## What is approved
ONE state-list update to 4de99297: South Carolina on the LegBot list.

## What is NOT approved by this note
Any scrape; starting a LegBot run by hand (LegBot starts by itself at South Carolina's next archive that changes documents: the nightly one, free local model, about 5.5 hours, no paid call expected); any other state's LegBot (Ohio, D.C., New York stay as they are); SC embedding; Voatz (stays off); the Sunday schedule spread (held draft).

## Gates and way back
Gates: (1) verify main against the pin; (2) **read South Carolina 2027-2028 yourself: bills with text must equal bills (expected 677 of 677) and the archive for sc-f38c58a0773d must be finished; if not, stop and report (the condition is his)**; (3) no ddp-sync restart in the last 6 minutes; no manifest rollout or scrape mid-run for another state; (4) read back the host manifest after (sc legbot_replica true, every other line unchanged from 8699b56a). Before the first nightly archive hands off, check the Mac LegBot pool is not busy (CAMS: nothing running now). After the first South Carolina LegBot run: rows should cover about 677 bills (counts only). Way back: set sc `legbot_replica` back to false by another state-list update on his words (rows already written stay).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
