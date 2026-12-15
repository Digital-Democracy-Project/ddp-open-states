# GO (PM relay of Ramon's own words): ONE manifest rollout at ddp-open-states main 3407bacca18ddba066f349e05fe391202364f8aa: Kansas, Indiana, New Hampshire and Connecticut switch-on

**When:** 2026-12-15 about 00:25 UTC (PM session host clock; written about 00:55 UTC after the merges)

## His exact words (four pop-ups, each answered "Recommended")
* Kansas: "Yes, switch Kansas on (Recommended)" (OPEN-974, merged #770 -> 4608ed3a).
* Indiana: "Yes, Indiana on with the nightly schedule (Recommended)" (OPEN-1085, merged #758 -> 01ddcecf; status live + LegBot ON; the schedule is a separate note on the ddp-sync branch).
* New Hampshire: "Yes, New Hampshire on, Wednesdays (Recommended)" (OPEN-1030, merged #771 -> head 8fa00e89; schedule is the ddp-sync note).
* Connecticut: "Yes, Connecticut on with LegBot (Recommended)" (OPEN-1031, merged #772 -> 9abb9b1c; status live + legbot_replica true).

## What is approved
ONE manifest rollout of `jurisdictions.yaml` at the FINAL main commit **3407bacca18ddba066f349e05fe391202364f8aa** (validator OK 52; manifest suites 493 passed). The diff against the running manifest commit `3a31dd1d` is, by my read, EXACTLY: `ks` status scraping -> live; `in` status scraping -> live and `legbot_replica` false -> true; `nh` status scraping -> live; `ct` status scraping -> live and `legbot_replica` false -> true; plus the test file only. Prod verifies that diff before rolling out and STOPS on any other difference.

## What is NOT approved
New Jersey (its own words and the archive closing line are not in), any other state, any scrape or LegBot run trigger (LegBot starts only on its own triggers), the ddp-sync schedule entries (separate note), any other change in main.

## Gates (the prod agent checks, stops and reports on any difference; no automatic rollback)
* Prod's own checks of what is running (nothing in flight that a manifest change would disturb). Voatz stays OFF. No restart is approved here beyond whatever the manifest rollout procedure itself does.

## Rollback
Roll the manifest back to `3a31dd1d` (the previous commit); needs Ramon's own go.

## How this note came about
Ramon answered these pop-ups himself in the Project Manager session (his `/go` run) at the time above. This note is the PM's relay of his own words under the PM GO-note exception (never broader than he said). Review Tickets merged the pull requests named below; nothing is deployed. The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
