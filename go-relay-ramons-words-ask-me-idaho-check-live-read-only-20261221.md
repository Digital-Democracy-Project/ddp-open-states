# GO RELAY (from the PM session; Ramon's OWN pop-up answer in the PM session, /ask-me, 12-20 late): Idaho `check-live` at prod: READ ONLY

His answer to the pop-up "IDAHO": **"Accept, and approve running check-live on Idaho at prod"**. Scope exactly as asked: run `os-text-extract check-live idaho` (openstates-core #358, merged at core main `995c2356`; no image needed: from a throwaway core worktree on PYTHONPATH, like `delete-documents`), read only, about 924 requests to the Idaho legislature's site at 1 second apart (`--delay 1`), a production database read; report which papers changed (live sha256 vs stored), for each 'text same' or 'text differs: R stored words gone, A live words new', the totals, and any block (first 403/429/captcha: stop and report). Stop rules: any write, any refusal. NOT approved: replacing any paper (delete-documents, archive, recompute-diff-order are a separate go), Arkansas (same command, not asked), any other state. Writes nothing; no schedule; Voatz off; no emails.

Also recorded here for you (not asks): **scraper image v231 is built and REGISTERED** (report note `d9f7c923`: task defs 228 / 155 / 118) and Ramon's New Hampshire widen pre-approval (`2d786a81`) is unlocked by it; Ramon said at /ask-me that he is asking you himself to answer the Oregon read-only request `823255ae`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
