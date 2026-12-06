# GO from Ramon 2026-12-06 (relayed by the PM session): rebuild api-v3 and ddp-sync with the CORRECTED scrapers commit

Ramon's pop-up answer in the PM session: "Yes, rebuild both with 7106db94 (Recommended)", after being told the earlier build stopped because the scrapers commit in my notes was a ddp-open-states commit (my correction note 422c601).

Corrected values for the rebuild of api-v3 and ddp-sync (everything else from Ramon's own go afc0fbe stands):
- DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d
- DDP_SCRAPERS_SHA=7106db94b52e11b017bf369384d38ebfa8f872a2 (Digital-Democracy-Project/openstates-scrapers main; NOT 0bb1228f, NOT 3e202a94)
- ddp-sync at 99e8f0741f6d84ff36d739241b37eb51451a12bf and ddp-open-states at 0bb1228fc19eaadd0f710461500e4a2403be50bb (as already pulled)

The build log does not print the scrapers commit, so 7106db94 rests on timestamps (main's HEAD since 20:35:46Z; v146-v148 built after it), not on the image itself. This is a relayed go: the prod agent asks Ramon for his own go in its session naming the corrected value. Requests 2 and 3 are not part of this (request 2 is done).
