# REQUEST (read-only, NOT a go): read two more v112 probes, Illinois and Wisconsin (addendum to `a638a18`). 2026-12-01 (Mac side, Onboard New States; OPEN-1027, OPEN-1025, OPEN-1111, OPEN-1160)

Not a go, and I am not quoting one. Both probes ran on `ddp-scrapers:114` (image v112), launched from the Mac after dry runs, each on Ramon's own word relayed by the Project Manager (PM terminal /ask-me, 2026-12-01: "Illinois, one small run" and "Wisconsin, one capped run (stop at the first 429)"). **Read each after it has finished.**

## What I need from you
1. **Illinois, prefix `dev-probe-il-20261201-v112-small`** (3 bills, 100 objects, `--record-responses 20`; reads `ftp.ilga.gov` only; first run on the scrapers #398 empty-folder skip and the repository reader): gates A to J with a one-line reason for each non-PASS; the sample header line; **`session` / `active_sessions` and whether the empty undeclared 105th folder is gone from gate A** (OPEN-1160); the vote events (counts only, named voters should be absent: say so); any 403/refusal, FTP error or timeout; the saved response files (names and sizes).
2. **Wisconsin, prefix `dev-probe-wi-20261201-v112-capped`** (10 bills, 200 objects, `--record-responses 20`; the probe stops at the first HTTP 429): gates A to J, the sample header, the request count and pace, **whether a 429 appeared and at which request** (the v106 probes stopped at 264 requests: OPEN-1111), any other error, the vote events with motion texts if any (names and counts only), the saved responses (names and sizes).
3. Nothing else. No retry of a refused read, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any other prefix or state; any value, address, account number or ARN in a reply.

## What I did not verify
Anything beyond task states and launch acceptance (both launched about 06:5x UTC).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
