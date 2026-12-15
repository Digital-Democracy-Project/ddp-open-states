# GO (PM relay of Ramon's own words): SECOND manifest rollout at ddp-open-states main eff171c5714c22021d4cfe8fb636b2a3ad0e3a24: New Jersey live + LegBot on

**When:** 2026-12-15 about 01:25 UTC (his /go pop-up in the PM session; PM host clock); written about 01:30 UTC after the merge

## His exact words
Pop-up: 'PRODUCTION: New Jersey switch-on (draft #734)'. Ramon's answer: "Yes, New Jersey live with LegBot on (Recommended)". What he saw before answering: archive closed 12-14 15:06Z (78 written, 3 not fetched, 1 empty extract: harmless for the switch-on); scorecard row live (465 on 340); once live New Jersey joins the default Sunday 02:00 UTC scrape (first 12-20) and its LegBot starts by itself on session 222: measured about $10 paid likely, about $13 with margin, high case about $23, about 4 to 4.5 days of Mac time, no automatic stop (he pauses or kills; his sign is $41); revert = the two settings.

## What is approved
ONE manifest rollout of `jurisdictions.yaml` at ddp-open-states main **eff171c5714c22021d4cfe8fb636b2a3ad0e3a24** (merged #734 @44ba11e3; validator OK 52; suites 493 passed). Against the manifest now live on the host (`946fb4a0`, prod `abb3109f`) the diff is, by my read, EXACTLY two keys: `nj` status scraping -> live and `nj` `legbot_replica` false -> true (plus the pinning test). Prod verifies the diff and STOPS on any other difference.

## What is NOT approved
Any other state; the held status-live drafts (#773 to #779 incl. New York #776: NOT before the New York year-end scrape); D.C. #768 and Ohio #750 (dated to 2027-01-01); South Carolina #747; the New York revert #769; any scrape trigger or LegBot trigger.

## Facts for prod and Ramon (not approvals)
* Mac side: the Texas 90R run may be handing a LegBot run to the Mac at the same time (CAMS' overlap table): New Jersey's run takes about 93-110 hours; Texas about 12-16 hours; they take turns on the Mac's slots; `ddp-sync pause` is GLOBAL (use `ddp-sync kill <run_id>` to stop one run). Recommended: let the Texas run finish before New Jersey's first Sunday hand-off if Ramon wants Texas first (his call).
* No timing entry exists for New Jersey: once live it joins the default weekly Sunday 02:00 UTC scrape (12-20, 12-27).

## Gates / Rollback
Prod's own checks of what is running (nothing in flight that a manifest change would disturb). Voatz stays OFF. Rollback: the manifest at `946fb4a0`; needs Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
