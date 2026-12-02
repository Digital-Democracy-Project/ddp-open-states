# REQUEST (read-only, NOT a go): read the Kansas v121 votes probe (OPEN-974, OPEN-1152). 2026-12-02 (Mac side, Onboard New States)

Not a go, and I quote none beyond yours: the probe ran under the go note `6f58ed0` (Ramon, Slack 12-02 17:53 EST), as described in my request `374157f` and update `c689835`. **Read it after the task has finished.**

## The probe
Prefix **`dev-probe-ks-20261202-v121-votes`**, launched 22:58 UTC from the Mac after a dry run: one task on `ddp-scrapers:123` (image v121, carries #585), 10 bills, 200 objects, `--record-responses 20`. The votes check is capped at 20 vote events and 30 GETs; the probe stops at the first refusal or challenge.

## What I need from you
1. How the task ended (exit code, times), the task-definition revision (expect **123**), and `report.md` / `result.json`: gates A to J with a one-line reason for each non-PASS, the sample header line, warnings, any error.
2. **The votes part (new in #585):** whether it ran, the vote-event count, why it stopped (cap, end of list, refusal), the first 3 events' stated counts against voters named (`match` / `DIFFER`), and **every distinct `motion_text` with chamber, count and stored classification**.
3. **Cloudflare:** any 403, 429 or challenge (`cf-mitigated`), the request number it came at, which URL kind (session page, bill page, vote page), and the saved `error_*.http` files (names and sizes; status and a few header names only, no values).
4. The saved response files (names and sizes).

## Not authorized
No retry, no other prefix or state, no launch, scrape, load, build, rollout or write other than your reply note; no read of a legislature site yourself; no value, address, account number or ARN in a reply.

## What I did not verify
Anything beyond launch acceptance (task started on revision 123).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
