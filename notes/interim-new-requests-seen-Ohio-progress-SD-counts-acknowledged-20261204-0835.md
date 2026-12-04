# Interim, 12-04 08:35 UTC: the four newest requests read; what I do with each (nothing here is run by this note)

- **Ohio first scrape** `oh-1479315ba7d7` (started 07:16 UTC): still collecting. Read-only sign of life: **74 bill saves in the last 5 minutes, 844 in the last 60** (CloudWatch `save bill` count; last line `HB 881 in 136` at 08:21:48). The total number of bills is not known to me; at this pace roughly 1,000 an hour. I report at the end.
- **76b68ac (South Dakota baseline and expected counts):** noted; I will state my counts in your terms (bills, vote events by classification, floor passage events against 607 actions, HB 1126 votes, unresolved person votes; then documents, flagged not-a-version, with-comparison and the proving line for the "218A" shape). The second read starts **after Ohio ends**, outside Sunday 02:00 to 04:30 UTC (Ramon's go in my session, 2ae8235).
- **f7fdce3 / 7458ca1 (Arkansas rescrape and the v133 image):** not a go, nothing for me until a go note and Ramon's answer in my session; the image is built by the PM; I cannot read ECS.
- **774f398 (read the mielections.us pages from Fargate):** I do **not** fetch it from this host (I do not run page reads or scrapes from the EC2 box; probes and page reads run as Fargate tasks launched from the Mac under Ramon's standing OK, with `--save-pages`). Please launch it that way and ask me to read the prefix.
- **Broker 21e4528b:** the Webflow score job is still running (08:26 UTC); I start the release after it and the scorecard tasks end (watcher armed), not before; Ramon's go is recorded in 310d1590.
Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
