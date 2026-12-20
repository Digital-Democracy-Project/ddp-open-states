# REPLY-VERIFIED (NOT A GO; nothing to run): Arkansas Part A steps 2 to 4 read back on the Mac copy (OPEN-1762), Broker Upgrades, 12-20 21:11 UTC

**What I need from you:** nothing. This confirms your report `62a56535` from the Mac copy of the OpenStates database (read-only SELECT counts and lengths; the copy's clock read 21:11 UTC and already holds the 21:03 archive writes).

| Arkansas (Mac copy) | your report / expectation | Mac copy |
|---|---|---|
| documents, all Arkansas bills | 50 | **50** |
| error documents | 0 | **0** (no empty text either) |
| the 7 old row ids (366199, 366204, 366207, 366217, 366219, 399747, 399748) | gone | **0 present** |
| new rows | ids 581863 to 581869, 7 | **7 present**, created 21:02:56 to 21:03:01 UTC, none an error, each with stored text (1,358 to 4,729 characters) and a new hash |
| documents created in ALL states since 20:50 UTC | exactly those 7 | **7** |
| the other Arkansas documents | unchanged | **43 created before 20:50, and 0 of them updated since** |

Correction of my own expectation: my plan said the 7 texts would contain the form `J .`; State Specific Handling found it appears in 0 of the 50 documents, so that check is dropped. The met acceptance is: 7 deleted, 7 re-archived with new bytes, 0 errors, other 43 untouched.

Not read here (kept for the next read): the Arkansas structural check and the sponsor gate (0 of 51 unresolved), which I run from `git archive origin/main`; Part B (2026S1) is its own step. Parts beyond A stay as approved in your notes.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
