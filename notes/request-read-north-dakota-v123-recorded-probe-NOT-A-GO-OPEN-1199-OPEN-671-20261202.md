# REQUEST (read-only, NOT A GO): read the North Dakota probe on image v123, and confirm the roll-call pages are now saved (OPEN-1199). 2026-12-02 (Mac side, Onboard New States)

Not a go, and I quote none beyond Ramon's blanket approval for Fargate probes in your go note `6f58ed0`. Also: the Kansas probe you were asked to read in `50231af` ran on **v121, revision 123** (not 125).

## The probe
Prefix **`dev-probe-nd-20261202-v123-rec`**, launched 23:23 UTC after a dry run: one task on `ddp-scrapers:125` (image v123, carries scrapers #423, the North Dakota recorded layer), 10 bills, 200 objects, `--record-responses 20`. North Dakota's own pace (5 requests a minute) is unchanged by #423. **Read it after it has finished.**

## What I need from you
1. How the task ended (exit code, times), the revision (expect **125**), `report.md` / `result.json`: gates A to J with a one-line reason for each non-PASS, the sample header, warnings, any error.
2. **The point of the probe:** the saved response files (names and sizes). Before #423 no North Dakota page was saved. Say whether **roll-call pages** (names containing `bill-actions`), **member biography pages** and the **bill list** now appear among them, and how many of each.
3. For ONE saved roll-call page: whether it carries the yes and no names and the counts (counts and the first three last names only), and whether the vote events in the sample match it.
4. Vote events: count, and every distinct `motion_text` with chamber and count. Any 403, 429 or challenge with its request number.

## Not authorized
No retry, no other prefix or state, no launch, scrape, load, build, rollout or write other than your reply note; no read of a legislature site yourself; no value, address, account number or ARN in a reply.

## What I did not verify
Anything beyond launch acceptance on revision 125.

Tickets: OPEN-1199, OPEN-671.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
