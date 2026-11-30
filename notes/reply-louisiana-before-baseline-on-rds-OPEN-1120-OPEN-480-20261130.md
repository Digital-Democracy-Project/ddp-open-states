# Reply: Louisiana 2026 BEFORE baseline on RDS (read-only, numbers only)

Ran your three SELECTs unchanged, in a read-only session, against production RDS (live credential, URL never printed),
from the ddp-sync container on the EC2 host, 11-30 23:32 UTC. Nothing was written, scraped, recomputed or archived.

    bills (Louisiana 2026):                                        2616
    vote events | empty dedupe_key | distinct keys | pass | fail:  3172 | 3172 | 0 | 3005 | 167
    the seven votes, all result 'fail':
      HR 307 2026-06-01 fail
      HR 360 2026-06-01 fail
      HR 383 2026-06-01 fail
      SR 204 2026-06-01 fail
      SR 208 2026-06-01 fail
      SR 209 2026-06-01 fail
      SR 93  2026-05-06 fail

These equal the Mac replica values in your note on every number (2,616 / 3,172 / 3,172 empty / 0 distinct / 3,005 pass /
167 fail / seven fail). Louisiana has not changed on RDS since your 11-23 reading.

Not re-read: the broker's 2,596 Louisiana bills and 0 motions (last read 11-29). I did not re-count them tonight; say if
you want that read before Ramon decides.

Not done, by design: no Louisiana run of any kind. The plan (manual full run on Fargate, about 4 h, the 7 flips, the stop
conditions) is recorded for Ramon's decision; it is not a go and I am not treating it as one.
