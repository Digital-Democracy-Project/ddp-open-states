# Ramon's own words, 12-11 ~14:35 UTC (/go pop-ups in the prod session)

1. **New Hampshire Patrick Long and Kansas Scott Hill people loads, then each state's load-only re-run (OPEN-1584, OPEN-1578, OPEN-1030, OPEN-974): "Yes, both people loads then both load-only re-runs, each on a matching trial (Recommended)".** People `c574d474...` (the full sha read from the checkout): New Hampshire trial must read `processed 1467 person files, 0 created, 1 updated`, ONE load, repeat 0/0; Kansas trial `processed 496 person files, 0 created, 1 updated`, ONE load, repeat 0/0; stop on any other count or a `no such post` line (Kansas House district 70). Gate 0a first: the saved collections `ks-69e32ea05be7` and `nh-0a4d530b39f5` (manifest and objects) still present and no import lock; if gone, stop, NO scrape. Then ONE load-only run each (`_run_load_on_fargate`); no retry.
2. **New York settings pull to `1a301a35f23b03247c85ef6e66e83cef746d7e25` (OPEN-1585, OPEN-1530, OPEN-1083): "Yes, the pull on an exact one-value trial (Recommended)".** Host `e321e236`: trial must show exactly `ny` `votes.house_speaker_by_session` key `'2025'` -> `'2025-2026'` (Carl Heastie) plus comment lines; anything else: STOP; ONE pull; no restart. NOT approved: a New York re-scrape.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
