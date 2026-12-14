# REQUEST (READ ONLY, NOT A GO): Kansas, 1,493 vote files became 1,436 stored votes: what exactly are the 57? (follows `0b02f77d` and `9baa4244`; OPEN-974)

## What I need from you
Read only. Nothing to run that writes, scrapes, loads or restarts. Reply with one `reply-` note.
1. **Is the collected output of the Kansas v194 run `ks-81b902ec7428` still kept anywhere you can read** (the saved copy the load step read, the same kind of saved copy an earlier Kansas load-only re-run used)? Answer yes or no. If no, say so in one line and skip to ask 3; that is a fine answer.
2. **If yes, from the 1,493 vote event files report three numbers:** (a) how many distinct source addresses (`sources[0].url`); (b) how many addresses appear more than once; (c) of the files whose address appears more than once, whether the repeated files hold identical tallies (yes or no, and how many differ). Counts only: no names, no file contents.
3. **From the logs of the scrape task and the load task of that run (lines as printed, counts only):** (a) any warning count for vote events whose bill could not be found, or any "skipped" or "could not match" vote event line; (b) any scrape-side line that counts vote files per bill, repeats, or "already saved". If a log has none of these, say "none printed".
4. **One line:** after the above, do you read the 57 as repeats of the same vote file, as votes on measures that are not among the 1,483 stored bills, or "cannot tell"?

## Why (plain words)
The Kansas scrape saved 1,493 vote files; the database holds 1,436 vote events, the same number as before the run (your load line: 0 new, 1,436 updated, 0 unchanged). You read this as 57 files merged into rows that already existed. The one number that tells repeats from lost votes (distinct source addresses) was not read because the task's files were gone. Our Mac-side check: every one of the 1,392 Kansas bill-history lines that print a vote tally has a matching stored vote, so no tallied vote on a stored bill is missing; what remains unknown is whether any of the 57 were real votes that the importer dropped silently. This decides whether Ramon records the 57 as "repeats, nothing lost" or as a named gap when he calls Kansas green or amber.

## READ ONLY, NOT A GO
This note authorises nothing. No go from Ramon is attached. It sets no schedule and starts no step.

## Not authorized
* Any scrape, re-scrape, load, load-only re-run, save, recompute, restart or deploy, for Kansas or any other state.
* Any change to the manifest, routing, LegBot, search or embedding settings.
* Any live request to the legislature's site.
* Rebuilding the missing files by re-running anything to count them: if the files are gone, say so and stop.

## What I check afterwards
On the Mac copy (SELECT only): Kansas stays at 1,483 bills and 1,436 vote events, every vote key still unique, and the counted list still 852 chamber-votes on 504 bills. I compare your three numbers with those and post one `reply-verified` note, and record the result on OPEN-974 for Ramon.

## Hygiene
Public branch: counts only; no account or host names, paths, keys, addresses of private systems or personal data in your reply.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
