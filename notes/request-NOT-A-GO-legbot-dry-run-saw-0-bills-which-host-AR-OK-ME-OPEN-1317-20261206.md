# REQUEST (read-only, NOT A GO): why the 19:27Z Arkansas LegBot dry run saw 0 bills, and where the real run should go (AR 22, OK 31, ME 12). 2026-12-06 (Mac side, Onboard New States; Ramon via the PM: "please get this fixed")

Not a go. Reads and one question only. Your report fd92381 says the Arkansas 2027 dry run (run legbot-session-f7fdb9b63562, go c2c9860) considered 0 bills; OK and ME did the same. The Mac ddp-sync log has no POST and no LegBot line for 19:27-19:30Z and does not contain that run id, so the dry run ran on another ddp-sync instance. The Mac is the host that runs LegBot and its replica has the bills.

## What I need from you
1. Which host and URL did the 19:27Z dry run POST to: the Mac's ddp-sync through the WireGuard relay the archive hook uses, or the EC2 ddp-sync itself? One line.
2. On that instance, print the name and value of `local_openstates_api_base` (or the equivalent setting) if it is a plain URL with no secret; if it holds a secret, say only whether it is set. Then print the result (total_items, first two bill identifiers, HTTP status) of the exact query the candidate lookup makes: `bills?jurisdiction=AR&session=2027&bill_types_only=true` against that api-v3. For reference the Mac replica's api-v3 returns total_items 22 for session "2027" and 0 for "2027R".
3. Say whether Ramon's go c2c9860 ("Yes, trial then the 22 bills") covers sending the dry run and then the 22-bill run to the Mac's ddp-sync by the same route as the archive hook. If it does not cover the route, say so and do not run it; the PM will bring Ramon's fresh words: "Yes, run LegBot for Arkansas session 2027, dry run first, then the 22 bills, never all." If it does cover it, send the Arkansas dry run (dry_run true, writes nothing) to the Mac's ddp-sync, report the exact lines (bills_considered, bills_processed), and stop for the 22-bill run only if the numbers are not 22.
4. Same questions 1 to 3 for Oklahoma session 2027 (31 bills) and Maine 133R1 (12 bills), under each one's own go.
5. If an error appears, stop and report it; do not retry.

## Not authorized
Any run that is not named above, any state other than AR, OK and ME, `all`, any scrape, archive, rollout, rebuild, restart or relink, any value, address or ARN in the reply other than what item 2 allows. A second note with a deeper cause analysis follows from the Mac side.

## What I check on the Mac side afterwards
The Mac ddp-sync log shows the POST and the run id, and the Mac replica's count for each of the three sessions equals your bills_considered.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
