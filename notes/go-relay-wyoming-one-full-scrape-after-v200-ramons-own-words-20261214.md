# GO RELAY for the production agent (the PM session relays Ramon's own go): ONE FULL Wyoming scrape of the 2027 session after image v200, 2026-12-14

**Ramon's own words (2026-12-14 ~04:00 UTC host clock, /go pop-up "PRODUCTION: one FULL Wyoming scrape of the 2027 session (image v200 first)", in the PM session): "Yes: build v200, then one full run (Recommended)".** The prod agent still acts only on his words in ITS session and checks what is running first: this note is context, not his go.

**Approved (as he said it):** after the PM has built and registered image v200 (core c359589b, scrapers 91e823d5 = #629 Wyoming 2027 row active; a PM facts note with the revision numbers will say so; until it exists there is nothing to run): ONE Wyoming scrape run as a FULL run (`full=true`, not incremental: Wyoming has ONE shared watermark key and an incremental run would skip 2027 bills whose last action is older than about the watermark minus 7 days), with the pipeline's own collect, load and archive steps, then read back that ALL 53 numbered 2027 bills are stored (House HB0002 to HB0031 = 30, Senate SF0002 to SF0024 = 23; HB0001 and SF0001 are not listed; the official page wyoleg.gov/Legislation/2027 shows them as 'Bill Number Assigned').

**NOT approved:** a second run, an incremental run before the full one, any other state, a relabel, recompute or restart, Voatz (stays OFF). Do the full run BEFORE the next scheduled Wyoming run (Sunday 2026-12-20 02:00 UTC), because after v200 a scheduled run includes 2027 incrementally.

**Gates and stops:** read what is running first; stop on the first 403 or 429; stop on any error; report counts only (bills per session, the 53, errors).

**Rollback:** none needed for the image; deleting stored bills is your call and needs Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
