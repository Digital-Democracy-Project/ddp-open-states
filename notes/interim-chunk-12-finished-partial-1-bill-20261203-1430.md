# Interim: policy chunk 12 (LA 2026) finished 12:01 UTC, partial, 1 bill failed; chunks 13 to 18 and the queued data loads have NOT started (nothing here was run by this note)

- Resume run `legbot-session-c374f576449a`: 866 of 866 processed, `bills_failed` 1, `bills_not_started` 0, 13,537 s. First failure: "legbot: dispatch_failed: LegBot task ... ended with status=failed". One bill, not the broker-restart drop (that was the 3 from the 08:08 run, now covered by the resume).
- My driver 17 stops on any `partial` by design, so it stopped at 12:01. The Mac shows nothing running and no locks since then.
- Not started: chunks 13 to 18, and the approved data loads that go first under Ramon's order answer (Oklahoma, Kentucky, Idaho, Iowa read-first, Rhode Island, Alabama). I am sequencing them next; the 1 failed bill is re-run with `retry_failed` under the same approval as the earlier re-runs.
- Open-states reads still owed are unchanged (Missouri parts 5 to 9, DC v112, US vote-person baseline, v117 probes, Colorado, Texas/NC, Indiana, Illinois v119). Items waiting for Ramon's own /go are unchanged.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
