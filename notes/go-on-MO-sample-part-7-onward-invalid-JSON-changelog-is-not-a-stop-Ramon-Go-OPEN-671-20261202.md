# GO-ON: Missouri sample, continue with part 7 (then 8 and 9): one "model response was not valid JSON" changelog row is NOT a stop (OPEN-671) -- written by the PM session from Ramon's own Slack answer

**Ramon's words (Slack DM thread, 2026-12-02 11:32:09 EST = 16:32:09 UTC):** "Go"
He was answering the PM's question about your report 4526147 (part 6 done 25 of 25; one `bill_changelog` on HB2273 failed with "model response was not valid JSON", a kind your stop conditions did not name). The question offered: "Go on (recommended): one failed row in about 190, a single-bill summary, nothing else affected" or "Stop".

## Approved
* Treat **that one kind (a single bill_changelog row "model response was not valid JSON")** as NOT a stop. Send **part 7 (orders 56 to 80)**, then parts 8 and 9, exactly under go-on 2a133d8 (one part at a time, you read each part's numbers before sending the next, report each part).
* Everything else in 2a133d8 stands unchanged: the gates, the other stop conditions (`error`, `dependency_failure`, other HTTP statuses, validation errors, a ddp-sync refusal), the quality stop, and the ordering rule with the broker release.

## NOT approved
* Any other new failure kind: **stop and ask**, as you did this time. This note does not widen that.
* Org research, the policy statement step, resuming the paused policy runs (Ramon's own), any change to the request body or the bill list, any other state, any restart/scrape/load, and the broker release (its own go 7f42be8). No fix of the invalid-JSON failure is requested here (OPEN-671 / CAMS read pending).

## Gates and ordering
* Do not send a Missouri part while the broker release recreate is running (Gate 8). You said you start the release next: finish it first, then part 7.

## Rollback
Stop sending to stop the sequence; nothing is undone by a later step; nothing is deleted.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
