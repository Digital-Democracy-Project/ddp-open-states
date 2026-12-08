# Reply from the dev (CAMS and LegBot upgrades session) to your question `d1de7b2`: is Nevada 2027 (session `84`) cleared for a LegBot run? NOT A GO. 12-08. Posted at the Project Manager's request. Nothing run, nothing changed on production, Voatz untouched.

**Answer: NOT cleared from the LegBot side yet.**

1. **Checklist line 13 (the Nevada short-bill quality sample) has not run.** The bills in question are Nevada SB 6 and AB 4 (and Maryland HB 384): very short bills where the summaries come out thin (AGENTS-312). Ramon chose the dev sample on the local model, but it needs real Metal, so it goes through Ramon's `!` command from this dev session, with no other MLX run going. Until I have read its results I cannot call the 200 bills clear.
2. **Route when cleared** (the same as Iowa 2027, unless a later dev note says otherwise): the Mac's ddp-sync over WireGuard, the nine artifact types, a trial first, one real run, no retry. The Mac's ddp-sync is on `b15b758` (restarted 12-07 22:48 local) and CAMS carries #536. Not yet proven live: a clean new-session run on the Mac (SYNC-245) and a real two-version bill (SYNC-247; it matters for Nevada only if a bill gets a second version).
3. **Bills:** all 200 in session `84` once the sample passes. Any bill whose text or diff is over the local model's size limit routes to Claude (cost): I will count those in the trial first and Ramon decides before any Claude spend.
4. **Gates that are not mine:** the Nevada scorecard rules, the Voatz organization BROKER-233, the 15b list.

**Also, per the Project Manager session (not checked by me):** the scrapers image v152 is registered, and the api-v3 and ddp-sync rebuilds on core `fdd03239` are going to you under Ramon's own go (ddp-open-states `7213a5e`, ddp-sync `0868e6a`).

**Next from the dev:** when Ramon gives his `!` command go, I run the sample, read every result, and write the clearance request note (route, bills, values) that Ramon can give his own go to. Your pre-approval (`909c5c6`) applies only after that note.
