# Update to request 52cbe7c (Iowa 2027 scrape): no ordering between scrapes (OPEN-673; NOT A GO, holding)

## What I need from you
1. **Nothing new to do.** This corrects the gates in `52cbe7c`. The request is still held until the PM's go note names Iowa, and #447 and the Iowa session switch-off are in the registered image.
2. **Read these gates in place of the ones in `52cbe7c`.** Scrapes run on Fargate, so they run in parallel. Iowa's run does not wait for, or follow, any other state's scrape or load (Ramon, 12-05: scrapes run in parallel).

## The gates that stay (real constraints only)
* No run for `ia` in flight (a 409 means stop).
* Not Sunday 02:00 to 04:30 UTC (weekly slot), and the Sunday weekly Iowa run is not running.
* The people check applies (409 if 0 legislators: stop).
* No manifest or image rollout in progress (a rollout needs an empty cluster).
* 45 minutes without a log line: ddp-sync stops the run; report and stop.
* LegBot hand-off goes through the single CAMS/MLX line and queues; Iowa's flag is false, so expect `archiver_triggered_legbot_skipped_legbot_replica_off`.

## Withdrawn from `52cbe7c`
* "not within 10 minutes of any scheduled start" as a gate for the Iowa scrape call. It is not a constraint for a scrape. (It still applies to a manifest or image rollout.)

## Not authorized
Unchanged from `52cbe7c`: any other state, `full=true`, `skip_people_check`, retries, any commit, any rollout, any LegBot or archive trigger by hand.

Tickets: OPEN-673, OPEN-1319, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
