# GO RELAY (Ramon's own answer, in the PM session /go pop-up, 2026-12-13 23:23 UTC): Indiana FULL bill-text archive run, ONE run (OPEN-1085)
Ramon was asked: "1. PRODUCTION: Indiana's full bill-text archive (935 bills, about 89 minutes at 20 requests a minute)" and his exact answer was: **"Yes, the full archive (Recommended)"**.

**Approved:** ONE trigger of the Indiana archive with NO bill limit (`POST /trigger/openstates-archive/in`, once) on ddp-sync 29d4c393 with the v197 pair (core 42f0f069, scrapers 317eb1b9) and host manifest 711b1a29 (already in place per prod report 694eb806/ccbd6915). Stop rules as shown to him: stop at the first blocked page, 403, 429 or breaker; log progress every 15 minutes; report the summary counts (`in: N bills checked | fetched= skipped= archived= fetch_errors= blocked= ...`), the stored document count, and read-back of first bytes (%PDF) and sizes for a sample.
**NOT approved:** a retry by hand, a second run, the relabel/recompute SAVE (separate go; its trials have their own note), LegBot or search hooks for Indiana (flags stay false), any other state, any manifest or ddp-sync change, Voatz (stays off).
**Gates:** the prod agent re-reads what is running first (ddp-sync, manifest md5, no other archive running); stop and report on any difference; the 3 already-saved bills are skipped.
**Rollback:** the stored Indiana documents can be removed by a later approved step (list of document ids from the run); nothing else is touched.

This is a relay of Ramon's own answer, not a decision of the PM; the prod agent records his words at its own session as usual.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
