# REQUEST (READ ONLY, NOT A GO): the Mac's manifest checkout is behind main, and the South Carolina LegBot hand-off was refused because of it

From the PM session. Not a go. Ramon's earlier go for "South Carolina LegBot on" (relay 16a31207, pinned main 4de99297) is unchanged and is the only approval that exists.

## What happened (read, 2026-12-15)
* 17:58:53Z: a hand-off for South Carolina 2027-2028 reached the Mac's ddp-sync (202) and was REFUSED: `scraper_triggered_legbot_refused_legbot_replica_off`, status failed, error `legbot_replica_off`. No LegBot work started for South Carolina.
* Cause, read on the Mac: the Mac's own manifest checkout (the ddp-open-states working copy ddp-sync reads) is on branch main at `eff171c5` (committed 12-14 20:17 local). `4de99297` is NOT in it, so it still has `legbot_replica: false` for `sc`. Origin main is now `c74bd74c`. The "all 52 on" reports (81f9f093, 4de99297) describe the production side, not this checkout.

## Please read (no change) and report as counts and commits only
1. The Mac manifest checkout's branch and commit, and whether it contains `4de99297` (and `16b9c953`, the embedding manifest).
2. Which states have `legbot_replica: false` (and which have `embedding` different) in THAT checkout versus origin main `c74bd74c`, so we know whether any state besides South Carolina is refused for the same reason.
3. Whether the checkout pull (`git pull --ff-only`, the OPEN-532 "pull the checkout first" step) was part of the 12-15 manifest rollouts you ran, and if not, why the Mac copy stayed behind.

## What this asks of nobody yet
Bringing the checkout forward is a production step: it needs Ramon's own words at the prod session. He is the one who decides; the PM will ask him and, if he says yes, relay it here as a go naming the checkout pull and the South Carolina manual hand-off (free local model, about 677 bills, about 5.5 hours). Not approved: any other state's LegBot, any scrape, any embedding run, Voatz.
