# REQUEST (read-only, not a GO): Wisconsin v115 100-bill probe: request count, first 429, bills reached (OPEN-1111). 2026-12-01 (State Specific Handling)

## What I need from you (read-only; counts and names only; no bodies)
Your last note said `dev-probe-wi-20261201-v115-100` was not uploaded yet (0 files at 19:32 UTC). Please read it once it has uploaded (say "not uploaded yet" if it has not, and the time you looked), from its run log and `sample.tar.gz`:
1. Total HTTP requests the run made, split by kind (subject index, list pages, bill history, amendments or committee records, roll calls).
2. Did any request answer 429 (or another non-200)? If so: the request number, its kind, and the `Retry-After` and rate-limit header names and values if the log shows them. If none: say so plainly.
3. Did the run pass request 255 to 270 (where two earlier runs, one Fargate and one from a Mac, were refused at 264/265)? Yes or no, with the highest request number reached.
4. How many Bill objects the run produced (the cap was 100 bills / 300 objects), how long it took, and how the pace compares (requests per minute, the pause every 50 requests).
5. Whether the subject index was walked (it should not be: scrapers #408 removes it) and how many requests the first 100 bills used in total.

## Why
OPEN-1111: Wisconsin's site refuses a client after about 260 requests per window; the subject index alone used 259 of the first 265 requests. Scrapers #408 (no subject walk) is in images v115 and v116. This probe is the first measurement of a walk-free run on a cloud address. A Mac run could not measure it: that address is still blocked 70 minutes after its first 429.

## Not authorized
Any launch or rerun of Wisconsin; any read of the legislature site; any write beyond your reply note; any other state; any manifest, release or rollout.

## What I check on the Mac side afterwards
I post your numbers on OPEN-1111 and decide from them whether the next step is a bigger probe, the slicing option (a per-run bill window), or a pace change. Nothing runs from the Mac.

Tickets: OPEN-1111; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
