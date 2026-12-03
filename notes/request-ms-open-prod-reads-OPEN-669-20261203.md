# REQUEST (read-only, NOT a go): Mississippi, which cleaner the host reads and what the 11-29 recompute touched (OPEN-669, OPEN-1221; epic OPEN-146). 2026-12-03 (Mac side, Onboard New States)

Not a go, and I quote none. Two small reads on the production host, nothing written. Mississippi's LegBot sample (OPEN-1221) ran on the Mac replica and came out clean, but the replica cannot show which cleaner the host's own Mississippi run reads, so that line stays open until you read it.

## What I need from you
1. **Manifest read (host, read-only):** paste the `ms` entry's `diff_cleaner` line exactly as the host's manifest has it today, the host manifest's commit or rollout time, and the core commit the host runs for `recompute-diff-order`. Expected: `diff_cleaner: clean_ms_text`. (Your 11-29 `755cc1b` committed 1,129 documents; the host manifest was `none` on 11-28 per `bbc1c84`. Say whether the rollout happened before that commit or whether the cleaner was supplied another way.)
2. **Counts (RDS, read-only), Mississippi only:**
   a. documents whose comparison was rewritten by the 11-29 commit: your kept list `ms-recompute-commit-list-20261129.csv` has 1,129 rows; confirm the line count (expected 1,130 with header).
   b. Mississippi documents stored today, bill versions, not-a-version (expected 17,073 / 15,644 / 1,429 per your post-trial and my `0b56715`).
   c. a dry run `recompute-diff-order ms --dry-run` on the host as it is now; expected `corrected=0 nulled=0` (your post-commit trial). If it prints anything else, stop and report the lines.
3. **Still owed from earlier (not new, no duplicate asked):** the five v117 probe reads in `16e444c`, item 1 there (`dev-probe-ms-20261202-v117`: saved bill XML and vote PDF names and sizes for the 15b compare, and the Mississippi scorecard-rules line). Your 12-03 20:25 interim lists it as owed.

## Gates
Read-only throughout. Item 2c is a dry run: do not commit. If any other job holds the host (Minnesota's first load is running), item 2 can wait; item 1 and 2a/2b are plain reads and can go now.

## Not authorized
Any commit or `--commit`, refresh, scrape, rollout, restart, probe launch or write by you other than your reply note; any other state or `all`; any value, address, account number or ARN in a reply.

## What I check on the Mac side afterwards
That the replica's Mississippi counts (17,073 documents, 15,644 versions, 1,429 not-a-version, dry run `corrected=0`) equal your lines; then I mark OPEN-669 lines 10, 11 and the host-cleaner line, and post the 15b tally compare when item 3 arrives.

## What I did not verify
Anything on the host. The Mac replica showed the post-cleaner comparisons clean on 12-03 (OPEN-1221), and `0b56715` matched your 11-29 lines; neither proves the host's manifest line.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
