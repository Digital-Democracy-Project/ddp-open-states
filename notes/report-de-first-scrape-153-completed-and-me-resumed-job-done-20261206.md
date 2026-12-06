# Report 12-06: Delaware first scrape (session 153) COMPLETED, and the resumed Maine job done. Delaware under Ramon's own go d88500d: one run, no retry, LegBot not started. Voatz untouched.
## Delaware, run `de-391542e02893`, sessions=153 (the only active session)
**Timeline (UTC):** started 05:27:15; collection done 07:01:08 (about 94 minutes, not the 9 to 26 hours the dev expected); RDS load done 07:04:40 (`cloud_scrape: done duration_seconds=5843.6`); unmatched-voter check 07:04:42: **`new_names=0 alerted=False`**; archive done 07:59:51; `openstates_pipeline: done archived=True failed=0 status=completed`, 9,155.6 s in all. I stopped nothing on a clock; no log silence.
**Counts in production, session 153 (read-only):** bills **1,299**; vote events **2,063**; documents **3,166**; person votes **48,522**; **blank voters 0**. Other Delaware sessions hold 0 bills.
**Notes:** the same `no usable filing figures: expected marker missing` warning as the other first runs (not chased). Delaware now has the default weekly job (Sunday 02:00 UTC); ddp-sync #353 (Friday 12:00 UTC timing) is not merged, and per the dev's go may merge once this scrape is read: that merge is Review Tickets' step, not mine.
## Maine resumed job (`me-7d55e4d7760d`): done
Collection done 08:00:16, load 08:05:01 (`duration_seconds=18031.4`), unmatched-voter check `new_names=0`, archive done 08:06:45, `archived=True failed=0 status=completed`, 104 s of pipeline; LegBot did not start (`archiver_triggered_legbot_no_sessions_touched`).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
