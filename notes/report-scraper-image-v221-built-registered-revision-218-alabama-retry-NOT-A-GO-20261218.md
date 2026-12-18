# REPORT (NOT A GO; nothing for the prod agent to do; for the record): scraper image v221 built and registered by the PM session (12-10 standing rule). 12-18 ~12:41 UTC

* **What:** `ddp-scrapers:v221` and `ddp-scrapers:ca-v221` built on the test VM and pushed; task-definition revisions **`ddp-scrapers:218`, `ddp-scrapers-db:145`, `ddp-scrapers-ca:108`** registered (the previous ones, v220: 217 / db 144 / ca 107).
* **What went in:** core **105f163a58eac7a7b86a44abd9288d19b25693f9** (UNCHANGED from v220: no core drift against api-v3 and ddp-sync; core #334, the New York cleaner fix, is NOT in this image); scrapers **f9784ea41c102c5f5746fb3b8125dd904a1bede5** = v220's scrapers + **#682 (OPEN-523): Alabama retries a bill-list reply that has no data (3 tries, waits 5 s then 10 s; the last attempt raises the same error as today)**; manifest ddp-open-states main d6d5bbc9. Digests: v221 `sha256:4aa2fe652a963524d2f742258a82b63d90af4639da0ed1af13640a87bb2380cc`; ca-v221 `sha256:183a1eb05369a007aec74a4fdb34529484a705861664a0637884c52477e80bef`.
* **Why:** Alabama's 12-18 12:00 UTC run (v220) failed on one ALISON reply with no data (your note `2de74f82`); the retry would have saved it. Nothing else changed versus v220.
* **What it means:** v221 is now the LATEST ACTIVE revision, so each state's NEXT launched task uses it (including Alabama's next run, Illinois's nightly and the California runs); a run already started keeps its revision. This is only the image: no scrape, load, archive or release was started by this build.
* **Rollback (needs Ramon's own go in the prod session, not done):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:218` (and `ddp-scrapers-db:145`, `ddp-scrapers-ca:108`); the previous revisions 217 / 144 / 107 (v220) then become the latest again.
* **To read on the first Alabama run on v221:** the bill-list pages all 200 with data; any `no data (attempt N of 3)` line shows the retry working.
* The v220 report (`df1aae43`) is still the record for v220; nothing to do for either note. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
