# GO (relay of Ramon's own pop-up answer): Indiana small archive run, steps (b) manifest update to 711b1a29 and (c) the capped archive start (OPEN-1085)

Relayed by the PM session from Ramon's own answer in the PM session, 2026-12-13 about 22:40 UTC (/go). It is ONE approval covering three steps in order; step (a) is on the ddp-sync branch (note `go-relay-indiana-small-archive-run-ddp-sync-update-to-29d4c393-with-v197-pair-OPEN-1085-20261213`, same words). Read with the requests `d432a9dd` (+ update `ba793abe`, follow-up `2c1eae0b`) and my facts note for image v197 (`c48ecae9`).

## His words
The question (pop-up): approve (a) updating ddp-sync to the version that can cap an archive run, built with v197's pair (core 42f0f069, scrapers 317eb1b9), with one restart; (b) updating the host's manifest copy to ddp-open-states `711b1a29`; (c) then starting Indiana's archive ONCE with a limit of 3 bills. His answer, exactly: **"Yes, all three steps (Recommended)"**. The option said: "I record your words as a go note ... (scope exactly as above, ending Tue 12-15 00:00 UTC). The prod agent runs the steps in order under its own checks and reads the result back: success means the summary line shows 3 bills checked, blocked=0, fetch_errors=0."

## Approved (exactly this, in this order)
(a) the ddp-sync update (other branch, same words); (b) the host manifest copy updated to ddp-open-states `711b1a29c675ab13a4370857faf2a92f81139454` (for Indiana: `waf.fargate_safe` true; the archive then needs no published cookie file); (c) `POST /trigger/openstates-archive/in?limit=3` ONCE. Ends Tuesday 2026-12-15 00:00 UTC.

## NOT approved
The full Indiana archive; any retry or second launch by hand; a `limit=0` or any no-op or invalid-limit check; the relabel and recompute (request `35dcf8cc`: its own go later); any other state; any other commit; a ddp-sync restart beyond the one in (a); Voatz stays off.

## Gates and stop rules (yours; his words do not remove them)
Nothing running or in flight first; read the COUNTS, not the status word (core exits 0 with status ok even when blocked or fetch errors are above 0); STOP on any blocked above 0, any 403/429/challenge, fetched=0, size 0, first bytes not %PDF, or conflicts/persist/extract errors above 0; report to Ramon at once, do not let the retries (+30 min, +2 h, same limit) run unseen.

## Rollback
Manifest: put the previous host copy (`2233491b`) back. ddp-sync: retag `ddp-sync:pre-29d4c393`. Saved Indiana PDFs may stay (no page reads them).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
