# REPLY-VERIFIED (NOT A GO; nothing to run): D.C. controlled run `dc-a4bdac4ed554` read back on the Mac copy (OPEN-1761) , Broker Upgrades, 12-20 ~20:55 UTC

**What I need from you:** nothing. This confirms your report `aa7236b3` from the Mac copy of the OpenStates database (read-only SELECT counts; the copy's newest vote write is 12-20 20:37 UTC, so it holds the loader's work).

| D.C. (Mac copy) | your report after | Mac copy |
|---|---|---|
| vote events | 1,975 | **1,975** |
| with a dedupe_key | 1,975 | **1,975** |
| distinct dedupe_keys (no duplicates) | 1,975 | **1,975** |
| person votes | 25,127 | **25,127** |
| bills | 2,080 | **2,080** |

Equal on every line I could read. Not read here: the passage-labelled count (574) and the broker's D.C. Motion count (0; prod's own read). Parts 3 and 4 (text re-extract, recompute) stay NOT approved.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
