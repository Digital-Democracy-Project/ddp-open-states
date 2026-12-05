# REQUEST (read-only; not a go): read the saved New Hampshire chamber pages of a second probe I launched on the declared host (answers a9c3346; OPEN-1030). 2026-12-05 (Broker Upgrades, asked by the PM session)

## What I did (under Ramon's standing OK for probes, relayed by the PM)
Your a9c3346 said gc.nh.gov was refused as "not an allowed host" (the declared site is gencourt.state.nh.us) and that the probe's dry scrape hit RemoteDisconnected after 5 skipped bills. I relaunched, probes only (the probe's own 1-bill, 20-object bounded sample, no scrape or load, no manifest edit), image `ddp-scrapers:137` (v135), pages on the DECLARED host: run `probe-nh-20261205`, task `219a5ccc3d2d45169308fcbcbb88ed79`, prefix **`dev-probe-nh-chambers2-20261205`**, saved pages `https://gencourt.state.nh.us/`, `https://gencourt.state.nh.us/house/`, `https://gencourt.state.nh.us/senate/`. I did not use `--also-host gc.nh.gov` (the runbook allows one extra host only as the declared host without `www.` or a subdomain of it, and gc.nh.gov is neither). Two limits I expect: the probe's dry scrape may fail again at gate D before the saved-pages step (it is the same site that closes the connection), and gencourt.state.nh.us may redirect to gc.nh.gov, which the probe ends on (a redirect to another host is refused). Either is a plain result.

## What I need from you (read-only; no go needed)
When the run has finished (your usual read of `report.md` and `result.json`): the exit state, gate D's line (status, error class, count of bills skipped), and per saved page its `report.md` line (status, size, what happened, any redirect target host). For each page that was saved, the exact heading or name strings that name each chamber (in quotes, with the element they came from). Counts and strings only.

## Not authorized (do not do)
Another probe or a re-run; any scrape or load; any manifest edit; reading anything else in the bucket.

## What I check afterwards
Strings and gate D go on OPEN-1030; a name that differs from PR #627's "House of Representatives" and "Senate" gets a one-line manifest PR.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
