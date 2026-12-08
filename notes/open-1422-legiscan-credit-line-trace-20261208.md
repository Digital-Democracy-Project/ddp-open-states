# OPEN-1422: does the LegiScan credit line (the vote event's second source) survive each layer?

Read-only trace on code, 2026-12-08. Nothing requested from legiscan.com or ilga.gov; no database touched; no production.
Spec: ddp-infra `PLAN-illinois-legiscan-named-votes.md` section 5 (the credit rides on the second source of the vote event, a
legiscan.com permalink, added by the reader in OPEN-1420 / scrapers PR #500) and section 10 step 4.
Commits read: openstates-core 647bb399, api-v3 66bde0cc (both in this repo), ddp-broker-py 662e4d50, ddp-next origin/main 9392afe9.

## Plain answer

**The credit line does NOT show where named votes show.** Path by path: the source survives core's
import and api-v3's bill answer (`include=votes`); api-v3's legislator-votes answer leaves it out; the broker, reading the bill
answer, keeps only a vote's first source (stored) and returns none on the three answers that carry named voters (bill votes,
bill scorecard, legislator votes); and ddp-next, which draws named voters from the scorecard (`BillDistrictVotes`, the only bill
page surface with names) and from the legislator votes answer (`LegislatorRecordedVotes`), shows no source or credit.

## Table

| Layer | Keeps / returns the second source? | Where |
|---|---|---|
| Scraper to core import | Yes. `sources` is a related model of the vote event; on re-emit core wipes and recreates it when it differs (so a changed source list replaces, not merges). | openstates-core `importers/vote_events.py:19`; `importers/base.py:518` (wipe and recreate); table `VoteSource`, `data/models/vote.py:108` |
| api-v3 `GET /bills?include=votes` | Yes. `votes.sources` is loaded and `VoteEvent.sources: List[Link]` is in the answer. | api-v3 `api/bills.py:91`; `api/schemas.py:464` |
| api-v3 `GET /people/{id}/votes` (a legislator's named votes) | **No.** `PersonVoteEvent` has no `sources`; the query does not load them. | api-v3 `api/person_votes.py:43` (model), `:170` (loads counts, not sources) |
| Broker read of api-v3 (schema) | Yes, parsed: `Motion.sources: List[Source]`. | `fetch/interfaces/OpenStates/openstates_schema.py:78` |
| Broker stored Motion | **Partly.** Only `sources[0]` is stored (one URL); the LegiScan permalink is second, so it is dropped. | `fetch/interfaces/OpenStates/openstates_service.py:1072`, `:1098`; `common/models/Motion.py` `source` |
| Broker bill answer `votes` (`/api/openstates/bills`, detail) | **No.** Counts, result, motion text only; no `sources`, no voters. | `common/serializers.py:1026-1049` |
| Broker bill scorecard (names every legislator on the bill page) | **No.** `ScorecardBillMotion` has no source field. (The old v1 row's `metadata.motion_source_url` is `Motion.source`, the first source only.) | `scorecard/scorecard_schema_v2.py:143`; `scorecard/scorecard_views.py:447,469,507` |
| Broker `GET /api/legislators/<key>/votes/` | **No.** `_vote_row` keeps date, motion, result, option, bill. | `ddpbroker/views/legislator_profile_api.py:718` |
| ddp-next bill page, legislators tab (names) | **No** source or credit. Type `ScorecardMotion` has none. | `src/components/explore/BillDistrictVotes.tsx:139,150`; `src/types/scorecard.ts:67` |
| ddp-next bill page, Roll-Call Votes (counts only) | No source shown (and no names, so no credit needed there). | `src/components/explore/BillVotes.tsx:34` |
| ddp-next legislator page, Recorded votes (names) | **No** source or credit. | `src/components/legislators/LegislatorRecordedVotes.tsx:123` |

Not exercised: no synthetic event was imported (the trace of the code is unambiguous at each line above; the answer shapes were
read from the response models, not from a live call).

## Gaps and the ticket each got (one per gap, no state-varying behaviour: keyed on the source, never on Illinois)

1. **api-v3 legislator votes drop sources** -> OPEN-1424. Add `sources` to `PersonVoteEvent` and load `VoteEvent.sources`. Small, no
   decision; but it is a change in the api-v3 fork with an image release, so left to the PM to place.
2. **Broker drops the second source and returns none on bill votes, scorecard motion and legislator votes** -> BROKER-739. Needs a
   decision (store the full list on the Motion with a migration and regenerate scorecards, or read it live).
3. **Website shows no credit** -> NEXT-369. Blocked by BROKER-739; shows the line when a motion's source is on legiscan.com.

Credit wording (the plan's): "Voter names: LegiScan (legiscan.com), licensed CC BY 4.0 (creativecommons.org/licenses/by/4.0);
matched to Illinois General Assembly vote counts by the Digital Democracy Project." with the data noted as adapted (matched and
reformatted), no suggestion LegiScan endorses us. The word "Illinois" in the line comes from the plan's text; the rule that
shows it is keyed on a legiscan.com source, and a second state would need the wording made generic (a decision for the PM, not
a state branch).

## For the plan, step 4 (not edited in this PR)

Step 4's check "one bill page, and one API or broker answer that returns a named voter list, to confirm the source link and credit
show" will fail today for the reasons above. Suggest adding: "Blocked by OPEN-1424, BROKER-739 and NEXT-369."

## Acceptance for the three gap tickets (added after the pm-review round)

The credit is decided from ALL of a vote event's sources: any source whose host is legiscan.com earns the line, in whatever
position it sits (the broker's `sources[0]` habit must not be copied) and in any state. Each ticket's test includes a LegiScan
source that is not second and one on a non-Illinois event. (The line's wording names Illinois because the plan's wording does;
making it generic for a second state is a PM decision, not a state branch.)
