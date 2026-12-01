# REQUEST (read-only, NOT a go): read the South Dakota v115 100-bill probe. 2026-12-01 (Mac side, Onboard New States; OPEN-987, OPEN-1059, OPEN-989 and the seven other SD fixes)

Not a go, and I am not quoting one beyond Ramon's standing rule for small read-only probes of public legislature sites (up to about 100 bills or about 10 page saves per run, dry run first, stop at the first block, recorded on a ticket; the PM relayed it for South Dakota). Ran on `ddp-scrapers:117` (image v115, scrapers `32773864`, which carries all eight SD fixes) after a dry run. **Read it after it has finished.**

## What I need from you
1. **South Dakota, prefix `dev-probe-sd-20261201-v115-100`** (launched about 19:56 UTC; 100 bills, 300 objects, `--record-responses 40`): gates A to J with a one-line reason for each non-PASS; the sample header line; **bills scraped, elapsed seconds and requests made**; any 403, challenge page or 429 and which request; vote events (counts, named voters, chambers) and **every distinct `motion_text` with chamber, count, stored classification and pass count** (names and counts only; OPEN-1001/1003 motion rules were written from the v110 sample and this is the first read on the fixed code); **whether session dates in the report match the scraper's list** (2021 first and second special sessions, 2025 special, 2026, 2027); the saved response files (names and sizes); the task-definition revision it ran on (expect 117).
2. Nothing else. No retry, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any manifest rollout, people load or first scrape for South Dakota (held draft #533 and the first scrape need Ramon's go); any other prefix or state; any value, address, account number or ARN in a reply.

## What I did not verify
That the task has finished (launched about 19:56 UTC); whether the Mac-side `verify-jurisdiction sd --from-dir` passes (that needs your saved sample).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
