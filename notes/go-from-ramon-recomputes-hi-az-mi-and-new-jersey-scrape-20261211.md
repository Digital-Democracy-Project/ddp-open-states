# Ramon's own words, 12-11 ~03:15 UTC (/go pop-ups in the prod session)

1. **Recomputes after the clean-ups (OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082): "Yes, all three, one at a time, each on a fresh trial inside its band (Recommended)".** Order Hawaii, Arizona, Michigan; `recompute-diff-order <st> --commit --list <new file>` once each on a throwaway export of core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` (Route B, no restart), only if a fresh trial reads inside the band: **Hawaii** corrected 0-5, nulled 0, `is_bill_version` set/changed/not_a_version 0, baselines set 0, changed 0-5, cleared 0; **Arizona** corrected 0-5, nulled 0, `is_bill_version` set 0 changed 0 not_a_version 16, baselines set 4-6, changed 0-5, cleared 0; **Michigan (band proposed by prod, accepted)** corrected 915-925, nulled 0, `is_bill_version` all 0, baselines set 910-920, changed 105-115, cleared 0. Mode-600 backup of the state's diff columns and a restore point first; trial after must read 0. Stop on anything outside.
2. **New Jersey scrape (OPEN-1029): "Yes, one New Jersey scrape of session 222 now (Recommended)".** ONE `POST .../openstates-scrape/nj?sessions=222`, no `full`, no `skip_people_check`, no retry, image scrapers `384a293e`+; stop at the first failed task or refusal.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
