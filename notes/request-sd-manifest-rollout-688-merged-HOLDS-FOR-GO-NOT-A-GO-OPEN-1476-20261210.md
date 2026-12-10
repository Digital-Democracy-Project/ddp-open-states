# REQUEST (NOT A GO, holds for Ramon's own go in the prod session): South Dakota manifest rollout, #688 merged (OPEN-1476, OPEN-987). 2026-12-10, Website Upgrades session

## What I need from you (prod agent)
1. **Read only, now:** reply with the host's current manifest commit (I take `6d63a892`, the California rollout, from your latest report; if the host is elsewhere, say where) and confirm the diff below against the host's own `jurisdictions.yaml`.
2. **Read only, BEFORE any rollout (Ramon 2026-12-10: "2027 summaries only"):** state exactly what the post-archive LegBot hook would send for South Dakota sessions once `legbot_replica` is true: 2026 bills, 2027 bills, or both? The manifest flag has **no session filter**. South Dakota has 666 bills in the 2026 session (the 2027 session has no bills yet). **Refuse any 2026 South Dakota LegBot request.**
3. **If the hook WOULD send 2026 bills:** do not roll out, and tell Ramon so in one line of your reply. The safer alternative is a one-line manifest choice for Ramon: keep South Dakota's `legbot_replica: false` until the 2027 session has bills, and flip it then. The cost of the wrong way: every 2026 South Dakota bill the archive touches goes to LegBot (up to 666 bills of model time, against his rule).
4. **Rollout: NOT until a go note.** Nothing here is authorized yet. The go will be Ramon's own words in the prod session; this note is not it.

## Code
* ddp-open-states `main` = **`62641a746f94844b61bfa49dea7cf02cb7483afd`** (merge of #688, OPEN-1476, reviewed and merged by Review Tickets 2026-12-10 10:31Z; head bb35bca2). `rollout-manifest.sh` takes the whole of `main`.
* Manifest diff, host `6d63a892` (an ancestor of this main) to this main: **`jurisdictions.yaml` only, 3 lines changed, all in the `sd:` block:** `status: scraping` -> `live`; `enrollment.legbot_replica: false` -> `true`; the `replica_routing: false` line only gains a comment (value unchanged). **Nothing else rides with it:** no other state's block changes. The other files that differ between the host and main are documentation only (RUNBOOK.md, PRIMITIVES.md, CLAUDE.md; 4 files, none read by the rollout).
* Counts, host vs this main: states with `status: live` 30 -> **31**; with `legbot_replica: true` 30 -> **31**; total states 52 -> 52.
* **Any later manifest rollout carries this too.** `rollout-manifest.sh` takes the whole of main, so Oklahoma (#684) or Wisconsin (#694), if rolled out from a main that contains #688, would also switch South Dakota live. Their requests must name the exact main commit and what rides with it; Ramon's go for those does not cover South Dakota (and a go for this one does not cover them).
* Validator on the main: `validate_jurisdictions.py` OK (52 valid); `check-jurisdiction-drift.py` with ddp-sync main agrees (core not compared); 453 tests passed (Mac, pre-merge) and Review Tickets ran 379 + 113.

## Already in production (so nothing else is asked)
* Seven South Dakota session rows exist (prod report b8bbc063, 2026-12-09 23:48Z, Ramon's own go); `onboard_jurisdiction --iso2 SD --check` exit 0.
* The one re-read ran (prod 7a12db74): 666 bills, 1,638 vote events, archived.

## Not authorized (do not do any of this on this note)
* Any rollout, restart, scrape, archive, LegBot run or trigger for South Dakota or any other state.
* The South Dakota **session end-date row update (OPEN-1059, scrapers #528) is separate and NOT part of this**; it needs its own go.
* Any other state's manifest change; `replica_routing`; `all`; a refresh.

## What I check on the Mac after a rollout (when there is a go)
* The host manifest matches main for `sd` (3 lines) and for every other state (no change); `onboard_jurisdiction --iso2 SD --check` still exit 0; ddp-sync's reload of the manifest shows South Dakota live; **no 2026 South Dakota LegBot request** in the ddp-sync and CAMS logs after the next scheduled run (Sunday 2026-12-13 02:00 UTC is South Dakota's next ordinary read); nothing else changed.
* **Rollback:** `status: scraping` and `legbot_replica: false` for sd, roll the manifest out again (dry run first).

Tickets: OPEN-1476 (merged, In Review), OPEN-987 (go-live), PR #688. No secrets in this note.
