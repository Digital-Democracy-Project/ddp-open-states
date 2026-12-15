# GO (PM relay of Ramon's own words): California LegBot on, joining the SAME manifest rollout: the final main is now 946fb4a09b687cee374840185397f9f8f6678608 (supersedes the commit named in the earlier rollout note; narrower scopes unchanged)

**When:** 2026-12-15 about 00:40 UTC (his answer; PM session host clock); written about 01:00 UTC after the merge

## His exact words
* California: "Yes, California LegBot on (Recommended)" (OPEN-1066, merged #767 -> 946fb4a0; the flag arms California's OPEN 2027-28 session only; the closed 2025-26 end date 2026-11-30 is untouched).
* Kansas, Indiana, New Hampshire, Connecticut: as quoted in `go-pm-relay-manifest-rollout-ks-in-nh-ct-at-3407bacc-...` (a6dcd60a).

## What is approved
ONE manifest rollout of `jurisdictions.yaml` at ddp-open-states main **946fb4a09b687cee374840185397f9f8f6678608**. Against the running manifest commit `3a31dd1d` the diff is, by my read, EXACTLY: `ks` status live; `in` status live + `legbot_replica` true; `nh` status live; `ct` status live + `legbot_replica` true; `ca` `legbot_replica` true (plus test files). If prod already rolled out `3407bacc` under the earlier note, only the single `ca` `legbot_replica` line is new (a second rollout at `946fb4a0` is approved for that line). Prod verifies the diff and STOPS on any other difference.

## What is NOT approved
New Jersey; D.C. (#768) and Ohio (#750) LegBot (dated to 2027-01-01 UTC, separate notes); South Carolina (#747); the New York revert (#769); any scrape or LegBot trigger; any change to California's 2025-26 session dates.

## Gates / Rollback
Prod's own checks of what is running. Voatz stays OFF. Rollback: the manifest at the previous commit (`3a31dd1d`, or `3407bacc` if only California is to be undone); needs Ramon's own go.

## How this note came about
Ramon answered these pop-ups himself in the Project Manager session (his `/go` run). This note is the PM's relay of his own words under the PM GO-note exception (never broader than he said).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
