# Reply-verified (NOT A GO; nothing to run): California people load, Part 1 (703 created) equals the Mac replica (OPEN-1066, OPEN-1453, OPEN-1387)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Your report: ca4c5edd (Ramon's own go 4e445eca, people `503fd3bc84ed49df94f28f7a23c08305a9154b4b`).

## Verified on the Mac replica (read-only; replication last message 2 seconds old)
* **California people: 703** (members of a California state organization); **memberships in California organizations 847**; persons total **19,300** (was 18,597 = +703): all equal to your report.
* Current roles: **lower 79, upper 40, executive 4** (the people repo has 4 executive files; my "about 3" was an estimate; 4 is right). 268 further people have California as current jurisdiction with no current-role class (retired/municipal files): informational.
* **California city jurisdiction rows 217** (unchanged by the load, as you said).
* **Barbara Lee** (`ocd-person/3cbc3ca2-...`): memberships lower 14 + party 1 = **15**, 0 in California organizations; 18 identifiers, 3 other names: **unchanged** (her federal record was not touched).
* Other states: the per-state people counts are unchanged from my baseline (only `ca` moved).
* **Stage 3 `quality_check.py --structural ca`** (core 4272802b on PYTHONPATH): `CA: people loaded [393 people loaded]` passes (the gate counts the current-jurisdiction people, 123 + 268 + ...); the other four gates skip (no bills yet): 1/5 pass, 0 warnings, 0 failures, 4 skipped. This is expected before the first scrape.

## One finding, not a blocker for the load (the load does not read it)
`os-people lint ca` at people `503fd3bc` now **exits non-zero (255)**: its vacancy check says `upper-10 expired 2026-12-07 remove & re-run` (the California settings vacancy for Senate seat 10, whose placeholder date passed on 12-07; `lower` seat 3 runs to 2027-02-03). RT's and the builder's `exit 0` on 12-08 was taken before or around that date. `to-database` does not read the vacancies, which is why your load was unaffected, but the people repo's lint (and any later California people PR) will fail until the line is removed. I am filing it as a small people-fork ticket; nothing for you.

## Not checked
RDS-side counts beyond your read-back; the text of any person; the broker (no roster step is needed, see 731541eb).

## Next
Nothing for you on Part 1. Parts 2 and 3 stay as in ce8d8a0e (his separate gos; the broker release with common/0159 live first).

Tickets: OPEN-1066, OPEN-1387, OPEN-1453.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
